"""Zip Jewelry — Etsy Open API ile TASLAK (draft) ilan oluşturma (D-028, D-030, D-032).

Kullanım:
  python etsy_draft.py <slug> --dry-run   -> yükü hazırlar ve kontrol eder, Etsy'ye YAZMAZ
  python etsy_draft.py <slug>             -> taslak oluşturur + görsel + video + varyant fiyatı + attribute,
                                             sonra geri okuyup DRAFT_READBACK.json yazar
  python etsy_draft.py --readback <slug>  -> yalnız geri okuma (mevcut draft_id)

Kurallar:
- Yayın YOK: state=active hiçbir yerde gönderilmez (D-021). Yayını Samet elle yapar.
- Varyant yapısı ŞABLONDAN birebir kopyalanır (ETSY_VARIATION_LOCK); yalnız fiyat ve SKU değişir.
- Fiyat: PRODUCT_REGISTRY etsy.price_try {"925 Sterling Silver": "...", "Micro Gold Plated": "..."} (price_match.py + fx_rate.py çıktısı).
- Ürüne özgü attribute'lar (ölçü, şekil, alıcı, taş…) şablondan KOPYALANMAZ; yalnız listing.json "api_properties" ile verilirse girilir.
- Mükerrer: aynı başlık veya aynı ürün adlı SKU Active/Draft'ta varsa DUR.
"""
import html
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_api as ea  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TPL = os.path.join(ROOT, "operations", "etsy_api", "templates")
TR = timezone(timedelta(hours=3))
SHOP = ea.SHOP_ID
APP = ea.API
T = ea.TIMEOUT

TEMPLATES = {  # kategori -> şablon dosyaları (2026-12-12 API'den okundu)
    "ring": {"listing": "ring_listing.json", "inventory": "ring_inventory.json"},
    "necklace": {"listing": "necklace_listing.json", "inventory": "necklace_inventory.json"},
    "bracelet": {"listing": "bracelet_listing.json", "inventory": "bracelet_inventory.json"},  # D-039: 17–23 cm × materyal
    "cuff": {"listing": "cuff_listing.json", "inventory": "cuff_inventory.json"},  # D-057: açık uçlu kelepçe S/M/L (19/20/21 cm) × materyal, Cuff Bracelets 1198
}
# Şablondan güvenle taşınabilen, ürüne özgü OLMAYAN attribute'lar
SAFE_PROPS = {"Material multi", "Gold solidity", "Spinner", "Adjustable", "Raw", "Band color"}
MATERIALS = ("925 Sterling Silver", "Micro Gold Plated")


def now():
    return datetime.now(TR).isoformat(timespec="seconds")


def jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def jsave(p, data):
    if os.path.exists(p):
        import shutil
        shutil.copy(p, p + ".bak")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(p + ".tmp", p)


def log_call(method, path, status):
    os.makedirs(os.path.join(ROOT, "logs", "runs"), exist_ok=True)
    with open(os.path.join(ROOT, "logs", "runs", "ETSY_API_LOG.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps({"at": now(), "m": method, "path": path, "status": status}) + "\n")


class Client:
    def __init__(self):
        self.s = ea.session()

    def call(self, method, path, **kw):
        time.sleep(0.6)  # ≤10 QPS sınırının çok altında
        r = self.s.request(method, APP + path, timeout=120, **kw)
        log_call(method, path, r.status_code)
        if r.status_code == 429:
            sys.exit("KIRMIZI: Etsy API 429 (hız sınırı). Durdu, tekrar deneme yok.")
        return r

    def ok(self, method, path, **kw):
        r = self.call(method, path, **kw)
        if r.status_code not in (200, 201, 204):
            raise RuntimeError(f"{method} {path} -> HTTP {r.status_code}: {r.text[:400]}")
        return r.json() if r.text else {}


def registry_entry(slug):
    reg = jload(os.path.join(ROOT, "operations", "PRODUCT_REGISTRY.json"))
    for p in reg["products"]:
        if p["slug"] == slug:
            return reg, p
    sys.exit(f"Registry'de ürün yok: {slug}")


def build(slug):
    """Yükü hazırla ve yerel kontrollerden geçir. Etsy'ye yazmaz."""
    reg, prod = registry_entry(slug)
    pdir = os.path.join(ROOT, "products", slug)
    lst = jload(os.path.join(pdir, "05_CHATGPT_LISTING", "listing.json"))
    up = jload(os.path.join(pdir, "07_FINAL_ETSY_IMAGES", "UPLOAD_ORDER.json"))
    cat = {"medallion": "necklace"}.get(prod.get("category"), prod.get("category"))
    if cat not in TEMPLATES:
        sys.exit(f"Kategori için API şablonu yok: {cat} (ring/necklace/bracelet). Ürün WAITING_SOURCE.")
    tl = jload(os.path.join(TPL, TEMPLATES[cat]["listing"]))
    ti = jload(os.path.join(TPL, TEMPLATES[cat]["inventory"]))
    sections = {s["title"]: s["shop_section_id"] for s in jload(os.path.join(TPL, "sections.json"))["results"]}

    errs = []
    prices = (prod.get("etsy") or {}).get("price_try") or {}
    try:
        price = {m: round(float(prices[m]), 2) for m in MATERIALS}
    except (KeyError, ValueError):
        errs.append(f"price_try eksik/bozuk: {prices}")
        price = {}
    title, tags = lst["title"], lst["tags"]
    if len(title) > 140:
        errs.append(f"başlık {len(title)} > 140")
    if len(tags) != 13 or any(len(t) > 20 for t in tags):
        errs.append("13 tag / ≤20 karakter kuralı bozuk")
    if lst.get("section") not in sections and not (cat in ("bracelet", "cuff") and not lst.get("section")):  # bileklik bölümü yok
        errs.append(f"bölüm bulunamadı: {lst.get('section')}")
    imgs = [os.path.join(pdir, "07_FINAL_ETSY_IMAGES", f) for f in up["order"]]
    # D-041: her ilanın SON görseli ambalaj fotoğrafı (çanta + kutular + kart)
    pack = os.path.join(ROOT, "brand", "reference", "PACKAGING_LAST_IMAGE.jpg")
    if not os.path.exists(pack):
        errs.append("ambalaj görseli yok: brand/reference/PACKAGING_LAST_IMAGE.jpg (D-041)")
    elif len(imgs) >= 20:
        errs.append("D-041: ambalaj görseli için yer yok (ürün görseli ≤19 olmalı)")
    else:
        imgs.append(pack)
    missing = [i for i in imgs if not os.path.exists(i)]
    if missing:
        errs.append(f"eksik görsel: {missing}")
    if not 1 <= len(imgs) <= 20:
        errs.append(f"görsel sayısı {len(imgs)}")
    vid = os.path.join(pdir, "07_FINAL_ETSY_IMAGES", "video_etsy.mp4")
    if not os.path.exists(vid):
        errs.append("video_etsy.mp4 yok (D-023 gerçek video zorunlu)")
    allowed = "SOLID GOLD ON REQUEST\nThis design can be crafted in solid gold on request."
    text = (title + "\n" + lst["description"].replace(allowed, "")).lower()
    for ok in ("24k gold plated", "24k micro gold plat", "24k micro gold-plat"):  # D-035: kaplama 24 ayar
        text = text.replace(ok, "")
    for forbidden in ("solid gold", "14k", "18k", "24k", "real gold"):
        if forbidden in text:
            errs.append(f"yasak ifade: {forbidden}")

    sku = prod.get("name_tr") or slug
    products = []
    for p in ti["products"]:
        pv = [{k: v[k] for k in ("property_id", "property_name", "value_ids", "values", "scale_id") if v.get(k) is not None}
              for v in p["property_values"]]
        mat = next((v["values"][0] for v in pv if v["property_name"] == "Material & Finish"), None)
        products.append({
            "sku": sku,
            "property_values": pv,
            "offerings": [{"price": price.get(mat), "quantity": p["offerings"][0]["quantity"],
                           "is_enabled": True, "readiness_state_id": tl["readiness_state_id"]}],
        })
    inventory = {"products": products, "price_on_property": ti["price_on_property"],
                 "quantity_on_property": ti["quantity_on_property"], "sku_on_property": ti["sku_on_property"]}

    create = {
        "quantity": tl["quantity"], "title": title, "description": lst["description"],
        "price": min(price.values()) if price else None,
        "who_made": tl["who_made"], "when_made": tl["when_made"], "taxonomy_id": tl["taxonomy_id"],
        "shipping_profile_id": tl["shipping_profile_id"], "return_policy_id": tl["return_policy_id"],
        "readiness_state_id": tl["readiness_state_id"], "shop_section_id": sections.get(lst.get("section")),
        "tags": ",".join(tags), "should_auto_renew": "true", "is_taxable": "true", "type": "physical",
        "is_supply": "false",
    }
    if create["shop_section_id"] is None:
        create.pop("shop_section_id")
    props_tpl = jload(os.path.join(TPL, TEMPLATES[cat]["listing"].replace("listing", "properties")))["results"]
    props = [{"property_id": r["property_id"], "property_name": r["property_name"], "value_ids": r["value_ids"],
              "values": r["values"], "scale_id": r.get("scale_id")} for r in props_tpl if r["property_name"] in SAFE_PROPS]
    extra = lst.get("api_properties") or []  # [{"property_id":..,"value_ids":[..],"values":[..],"scale_id":..}]
    props = [p for p in props if p["property_id"] not in {e["property_id"] for e in extra}] + extra

    return {"slug": slug, "errors": errs, "create": create, "images": imgs, "video": vid,
            "inventory": inventory, "properties": props, "price": price, "n_variants": len(products),
            "template_variants": len(ti["products"]), "reg": reg, "prod": prod}


def duplicate_check(c, title, sku):
    for state in ("active", "draft"):
        off = 0
        while True:
            j = c.ok("GET", f"/shops/{SHOP}/listings?state={state}&limit=100&offset={off}")
            for L in j["results"]:
                if L["title"].strip().lower() == title.strip().lower():
                    return f"aynı başlık {state} ilanında: {L['listing_id']}"
                if sku and sku in (L.get("skus") or []):
                    return f"aynı SKU {state} ilanında: {L['listing_id']}"
            off += 100
            if off >= j["count"]:
                break
    return None


def readback(c, lid, b):
    L = c.ok("GET", f"/listings/{lid}?includes=Images,Videos")
    inv = c.ok("GET", f"/listings/{lid}/inventory")
    pr = c.ok("GET", f"/shops/{SHOP}/listings/{lid}/properties")
    got_prices = {}
    for p in inv["products"]:
        mat = next((v["values"][0] for v in p["property_values"] if v["property_name"] == "Material & Finish"), None)
        o = p["offerings"][0]["price"]
        got_prices.setdefault(mat, set()).add(round(o["amount"] / o["divisor"], 2))
    checks = {
        "state_draft": L["state"] in ("draft", "inactive"),
        "title": html.unescape(L["title"]) == b["create"]["title"],  # API başlığı HTML-escape döndürür (&#39;)
        "tags_13": sorted(L["tags"]) == sorted(b["create"]["tags"].split(",")),
        "section": L["shop_section_id"] == b["create"].get("shop_section_id"),
        "images": len(L.get("images") or []) == len(b["images"]),
        "video": len(L.get("videos") or []) >= 1,
        "variants": len(inv["products"]) == b["template_variants"],
        "prices": all(got_prices.get(m) == {b["price"][m]} for m in MATERIALS),
    }
    out = {"listing_id": lid, "read_at": now(), "via": "Etsy Open API v3",
           "state": L["state"], "title": L["title"], "tags": L["tags"], "shop_section_id": L["shop_section_id"],
           "images": len(L.get("images") or []), "videos": len(L.get("videos") or []),
           "variants": len(inv["products"]), "prices": {k: sorted(v) for k, v in got_prices.items()},
           "properties": [{r["property_name"]: r["values"]} for r in pr["results"]],
           "checks": checks, "all_ok": all(checks.values())}
    jsave(os.path.join(ROOT, "products", b["slug"], "08_QUALITY_CONTROL", "DRAFT_READBACK.json"), out)
    return out


def create_draft(b):
    if b["errors"]:
        sys.exit("Taslak oluşturulmadı, yerel hatalar:\n- " + "\n- ".join(b["errors"]))
    c = Client()
    dup = duplicate_check(c, b["create"]["title"], b["prod"].get("name_tr"))
    if dup:
        sys.exit(f"Mükerrer, taslak oluşturulmadı: {dup}")
    L = c.ok("POST", f"/shops/{SHOP}/listings", data=b["create"])
    lid = L["listing_id"]
    print("Taslak oluşturuldu:", lid)
    # kayda hemen yaz (oturum kapanırsa kaldığı yerden bilinsin)
    reg, prod = b["reg"], b["prod"]
    prod.setdefault("etsy", {}).update({"draft_id": str(lid), "state": "draft", "via": "api",
                                        "draft_url": f"https://www.etsy.com/your/shops/me/listing-editor/edit/{lid}",
                                        "draft_created_at": now()})
    prod["stage"] = "ETSY_DRAFT"
    jsave(os.path.join(ROOT, "operations", "PRODUCT_REGISTRY.json"), reg)
    for rank, img in enumerate(b["images"], 1):
        with open(img, "rb") as f:
            c.ok("POST", f"/shops/{SHOP}/listings/{lid}/images",
                 files={"image": (os.path.basename(img), f, "image/jpeg")}, data={"rank": rank})
    print("Görseller:", len(b["images"]))
    with open(b["video"], "rb") as f:
        c.ok("POST", f"/shops/{SHOP}/listings/{lid}/videos",
             files={"video": ("video_etsy.mp4", f, "video/mp4")}, data={"name": "video_etsy.mp4"})
    print("Video yüklendi")
    c.ok("PUT", f"/listings/{lid}/inventory", json=b["inventory"])
    print("Varyantlar:", b["n_variants"])
    for p in b["properties"]:
        data = {"value_ids": ",".join(map(str, p["value_ids"])), "values": ",".join(p["values"])}
        if p.get("scale_id"):
            data["scale_id"] = p["scale_id"]
        c.ok("PUT", f"/shops/{SHOP}/listings/{lid}/properties/{p['property_id']}", data=data)
    print("Attribute:", len(b["properties"]))
    rb = readback(c, lid, b)
    print("Geri okuma:", json.dumps(rb["checks"], ensure_ascii=False), "| TAMAM" if rb["all_ok"] else "| SORUN VAR")
    return rb


def fill_copy(b, lid):
    """Samet'in Etsy'de 'Copy' ile oluşturduğu kopyayı ürünle doldurur (varyant yapısı kopyadan gelir).
    Yayın yok: kopya draft/inactive değilse durur."""
    if b["errors"]:
        sys.exit("Doldurulmadı, yerel hatalar:\n- " + "\n- ".join(b["errors"]))
    c = Client()
    L = c.ok("GET", f"/listings/{lid}?includes=Images,Videos")
    if L["state"] not in ("draft", "inactive"):
        sys.exit(f"Kopya ilan {lid} durumu '{L['state']}' — yalnız draft/inactive doldurulur.")
    if L["shop_id"] != SHOP:
        sys.exit("Kopya bu mağazaya ait değil.")
    inv = c.ok("GET", f"/listings/{lid}/inventory")
    names = sorted(v["property_name"] for v in inv["products"][0]["property_values"]) if inv["products"] else []
    tnames = sorted(v["property_name"] for v in b["inventory"]["products"][0]["property_values"])
    if names != tnames or len(inv["products"]) != b["template_variants"]:
        sys.exit(f"Kopyanın varyant yapısı şablonla aynı değil: {names} / {len(inv['products'])}")
    dup = duplicate_check(c, b["create"]["title"], None)
    old_draft = str((b["prod"].get("etsy") or {}).get("draft_id") or "")
    if dup and str(lid) not in dup and not (old_draft and old_draft in dup):
        sys.exit(f"Mükerrer: {dup}")
    upd = {k: b["create"][k] for k in ("title", "description", "tags", "shop_section_id", "taxonomy_id",
                                         "shipping_profile_id", "return_policy_id", "who_made", "when_made", "is_supply") if k in b["create"]}
    c.ok("PATCH", f"/shops/{SHOP}/listings/{lid}", data=upd)
    print("Metin/tag/bölüm güncellendi")
    reg, prod = b["reg"], b["prod"]
    if old_draft and old_draft != str(lid):
        prod.setdefault("etsy", {})["replaced_draft_id"] = old_draft
    prod.setdefault("etsy", {}).update({"draft_id": str(lid), "state": L["state"], "via": "copy+api",
                                        "draft_url": f"https://www.etsy.com/your/shops/me/listing-editor/edit/{lid}",
                                        "draft_created_at": now()})
    prod["stage"] = "ETSY_DRAFT"
    jsave(os.path.join(ROOT, "operations", "PRODUCT_REGISTRY.json"), reg)
    # eski (şablon ürünün) görsel ve videolarını kaldır, yenilerini yükle
    # Önce eskileri sil, sonra yükle: tersi Etsy'nin 20 görsel sınırına takılır (HTTP 400, 2026-12-14).
    # Silmeden önce yerel dosyalar ve sınır doğrulanır; yalnız draft/inactive kopyada çalışır (yukarıda kontrol).
    if len(b["images"]) > 20:
        sys.exit(f"Görsel sayısı {len(b['images'])} > 20 (Etsy sınırı); hiçbir şey silinmedi.")
    missing = [p for p in b["images"] + [b["video"]] if not (p and os.path.isfile(p))]
    if missing:
        sys.exit(f"Yerel dosya yok, hiçbir şey silinmedi: {missing}")
    old_imgs = [i["listing_image_id"] for i in (L.get("images") or [])]
    # Etsy en az 1 görsel ister (HTTP 400, 2026-12-15): sonuncusu yeni yüklemelerden sonra silinir.
    if old_imgs and len(b["images"]) > 19:
        sys.exit("Yeni görsel 20 — son eski görsel için yer yok; hiçbir şey silinmedi.")
    for iid in old_imgs[:-1]:
        c.ok("DELETE", f"/shops/{SHOP}/listings/{lid}/images/{iid}")
    for rank, img in enumerate(b["images"], 1):
        with open(img, "rb") as f:
            c.ok("POST", f"/shops/{SHOP}/listings/{lid}/images",
                 files={"image": (os.path.basename(img), f, "image/jpeg")}, data={"rank": rank})
    if old_imgs:
        c.ok("DELETE", f"/shops/{SHOP}/listings/{lid}/images/{old_imgs[-1]}")
    print("Görseller:", len(b["images"]), "| eski kaldırılan:", len(old_imgs))
    for v in (L.get("videos") or []):
        c.ok("DELETE", f"/shops/{SHOP}/listings/{lid}/videos/{v['video_id']}")
    with open(b["video"], "rb") as f:
        c.ok("POST", f"/shops/{SHOP}/listings/{lid}/videos",
             files={"video": ("video_etsy.mp4", f, "video/mp4")}, data={"name": "video_etsy.mp4"})
    print("Video yüklendi")
    # fiyat: yapı aynen korunur, yalnız offerings fiyatı + SKU değişir
    products = []
    for p in inv["products"]:
        pv = [{k: v[k] for k in ("property_id", "property_name", "value_ids", "values", "scale_id") if v.get(k) is not None}
              for v in p["property_values"]]
        mat = next((v["values"][0] for v in pv if v["property_name"] == "Material & Finish"), None)
        o = p["offerings"][0]
        products.append({"sku": b["prod"].get("name_tr") or b["slug"], "property_values": pv,
                         "offerings": [{"price": b["price"].get(mat), "quantity": o["quantity"],
                                        "is_enabled": o["is_enabled"],
                                        "readiness_state_id": o.get("readiness_state_id") or b["create"]["readiness_state_id"]}]})
    body = {"products": products, "price_on_property": inv["price_on_property"],
            "quantity_on_property": inv["quantity_on_property"], "sku_on_property": inv["sku_on_property"]}
    r = c.call("PUT", f"/listings/{lid}/inventory", json=body)
    if r.status_code >= 400:
        print("FİYAT GİRİLEMEDİ (API", r.status_code, r.text[:200], ") — Samet elle girer:", b["price"])
    else:
        print("Fiyatlar:", b["price"])
    # attribute: şablon ürüne özgü olanları sil, güvenli + ürüne özgü olanları yaz
    keep = {p["property_id"] for p in b["properties"]}
    for r0 in c.ok("GET", f"/shops/{SHOP}/listings/{lid}/properties")["results"]:
        if r0["property_id"] not in keep:
            c.ok("DELETE", f"/shops/{SHOP}/listings/{lid}/properties/{r0['property_id']}")
    for p in b["properties"]:
        data = {"value_ids": ",".join(map(str, p["value_ids"])), "values": ",".join(p["values"])}
        if p.get("scale_id"):
            data["scale_id"] = p["scale_id"]
        c.ok("PUT", f"/shops/{SHOP}/listings/{lid}/properties/{p['property_id']}", data=data)
    print("Attribute:", len(b["properties"]))
    rb = readback(c, lid, b)
    print("Geri okuma:", json.dumps(rb["checks"], ensure_ascii=False), "| TAMAM" if rb["all_ok"] else "| SORUN VAR")
    return rb


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "--readback":
        b = build(a[1])
        lid = b["prod"]["etsy"]["draft_id"]
        print(json.dumps(readback(Client(), lid, b)["checks"], ensure_ascii=False))
        return
    if a[0] == "--into":  # python etsy_draft.py --into <kopya_listing_id> <slug>
        fill_copy(build(a[2]), int(a[1]))
        return
    b = build(a[0])
    if "--dry-run" in a:
        print("HATALAR:", b["errors"] or "yok")
        print("Başlık:", b["create"]["title"])
        print("Bölüm id:", b["create"].get("shop_section_id"), "| taxonomy:", b["create"]["taxonomy_id"])
        print("Fiyat:", b["price"], "| varyant:", b["n_variants"], "/", b["template_variants"])
        print("Görsel:", len(b["images"]), "| video:", os.path.exists(b["video"]))
        print("Attribute:", [p["property_name"] for p in b["properties"]])
        return
    create_draft(b)


if __name__ == "__main__":
    main()
