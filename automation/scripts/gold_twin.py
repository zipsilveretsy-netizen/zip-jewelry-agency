"""Zip Jewelry — Altın ikiz (Gold Plated) TASLAK ilanlar (D-046).

Her ürün mağazada iki ilanla durur: gümüş ilan + "Gold Plated ..." ilanı. İkisinde de varyant yapısı
aynıdır (925 Sterling Silver / Micro Gold Plated, aynı fiyatlar). Altın ilanı farklı kılan: başlık,
13 etiket, açıklama (altın vurgulu) ve 1. sıradaki altın kapak (ChatGPT mockup, D-040).

Kullanım:
  python gold_twin.py scan                 -> tüm ilanları eşleştirir, eksik altın ikizleri yazar
                                              (operations/gold_twins/GOLD_TWIN_QUEUE.json). Salt okuma.
  python gold_twin.py fetch <silver_id>    -> gümüş ilanı API'den okur, görsel+videoyu indirir
                                              (operations/gold_twins/<silver_id>/). Salt okuma.
  python gold_twin.py create <silver_id> [--dry-run]
                                           -> gold.json (+ varsa cover_gold.jpg) ile TASLAK oluşturur, geri okur.
  python gold_twin.py fill <silver_id> <copy_id>
                                           -> 3 varyantlı kolyeler: Samet'in panelde kopyaladığı ilana altın
                                              metni yazar ve altın kapağı 1. sıraya ekler (envantere dokunmaz).

gold.json: {"title": "...", "tags": [13 etiket], "description": "..."}  (İngilizce, ajan yazar)

Kurallar: yayın YOK (state=active gönderilmez, D-021). Varyant yapısı ve fiyat gümüş ilandan birebir
kopyalanır (ETSY_VARIATION_LOCK). Mikro altın kaplama gerçek altın gibi sunulmaz. Medya depoya girmez.
"""
import html
import json
import os
import re
import sys

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_draft as ed  # noqa: E402  (Client, jsave, jload, now, SHOP, log)

ROOT = ed.ROOT
SHOP = ed.SHOP
GT = os.path.join(ROOT, "operations", "gold_twins")
MEDIA = os.path.join(os.path.expanduser("~"), "zip-media", "gold_twins")  # depo dışı (medya git'e girmez)
GOLD_PREFIX = re.compile(r"^\s*(24k\s+)?(micro\s+)?gold(\s+plated)?\s+", re.I)
FORBIDDEN = ("real gold", "pure gold", "14k", "18k", "solid gold ring", "solid gold necklace", "solid gold bracelet")
# "solid gold" yalnız "not solid gold" / "solid gold on request" bağlamında geçebilir (D-034)


def base_key(title):
    t = html.unescape(title).split(",")[0]
    t = GOLD_PREFIX.sub("", t)
    t = re.sub(r"\b(gold plated|gold)\b", "", t, flags=re.I)
    t = re.sub(r"\b(for men|for women)\b", "", t, flags=re.I)
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


def is_gold(title):
    t = html.unescape(title)
    return bool(GOLD_PREFIX.match(t) or re.search(r"\bgold plated\b", t.split(",")[0] + "," + t.split(",")[1] if "," in t else t, re.I))


def all_listings(c):
    out = []
    for st in ("active", "draft", "inactive"):
        off = 0
        while True:
            j = c.ok("GET", f"/shops/{SHOP}/listings?state={st}&limit=100&offset={off}")
            for L in j["results"]:
                out.append({"id": L["listing_id"], "state": st, "title": html.unescape(L["title"]),
                            "sku": (L.get("skus") or [None])[0], "taxonomy_id": L.get("taxonomy_id")})
            off += 100
            if off >= j["count"]:
                break
    return out


def scan():
    c = ed.Client()
    Ls = all_listings(c)
    groups = {}
    for L in Ls:
        groups.setdefault(base_key(L["title"]), []).append(L)
    missing, paired, gold_only = [], [], []
    for k, g in sorted(groups.items()):
        silver = [x for x in g if not is_gold(x["title"])]
        gold = [x for x in g if is_gold(x["title"])]
        if silver and gold:
            paired.append({"key": k, "silver": [x["id"] for x in silver], "gold": [x["id"] for x in gold]})
        elif gold:
            gold_only.append({"key": k, "gold": [x["id"] for x in gold], "title": gold[0]["title"]})
        else:
            s0 = sorted(silver, key=lambda x: (x["state"] != "active", x["id"]))[0]
            inv = c.ok("GET", f"/listings/{s0['id']}/inventory")
            nvar = len({v["property_name"] for p in inv["products"] for v in p["property_values"]})
            missing.append({"key": k, "silver_id": s0["id"], "silver_state": s0["state"], "title": s0["title"],
                            "sku": s0["sku"], "variations": nvar,
                            "method": "api" if nvar <= 2 else "panel_copy",  # 3 varyant: API 409
                            "duplicates": [x["id"] for x in silver if x["id"] != s0["id"]],
                            "status": "PENDING", "gold_id": None})
    missing.sort(key=lambda m: m["silver_id"])  # D-046: en eski üründen başla (ilan id = açılış sırası)
    os.makedirs(GT, exist_ok=True)
    qp = os.path.join(GT, "GOLD_TWIN_QUEUE.json")
    old = {m["silver_id"]: m for m in (ed.jload(qp)["missing"] if os.path.exists(qp) else [])}
    for m in missing:  # önceki ilerleme korunur
        if m["silver_id"] in old:
            m.update({k: old[m["silver_id"]][k] for k in ("status", "gold_id") if old[m["silver_id"]].get(k)})
    ed.jsave(qp, {"scanned_at": ed.now(), "listings": len(Ls), "paired": paired, "gold_only": gold_only,
                  "missing": missing})
    print(f"İlan {len(Ls)} | eşli {len(paired)} | yalnız altın {len(gold_only)} | altın ikizi eksik {len(missing)}")
    for m in missing:
        print(f"  {m['silver_id']} [{m['method']}] {m['status']:8} {m['title'][:70]}")


def fetch(sid):
    c = ed.Client()
    L = c.ok("GET", f"/listings/{sid}?includes=Images,Videos")
    inv = c.ok("GET", f"/listings/{sid}/inventory")
    props = c.ok("GET", f"/shops/{SHOP}/listings/{sid}/properties")["results"]
    d = os.path.join(MEDIA, str(sid))
    os.makedirs(d, exist_ok=True)
    imgs = []
    for i in sorted(L.get("images") or [], key=lambda x: x["rank"]):
        p = os.path.join(d, f"img_{i['rank']:02d}.jpg")
        if not os.path.isfile(p):
            r = requests.get(i["url_fullxfull"], timeout=120)
            r.raise_for_status()
            open(p, "wb").write(r.content)
        imgs.append(p)
    vids = []
    for k, v in enumerate(L.get("videos") or []):
        p = os.path.join(d, f"video_{k}.mp4")
        if not os.path.isfile(p):
            r = requests.get(v["video_url"], timeout=300)
            r.raise_for_status()
            open(p, "wb").write(r.content)
        vids.append(p)
    src = {"silver_id": sid, "fetched_at": ed.now(), "listing": {k: L.get(k) for k in (
        "title", "description", "tags", "taxonomy_id", "shop_section_id", "shipping_profile_id",
        "return_policy_id", "who_made", "when_made", "is_supply", "quantity", "materials", "skus",
        "should_auto_renew", "is_taxable", "item_weight", "item_weight_unit", "item_length", "item_width",
        "item_height", "item_dimensions_unit", "processing_min", "processing_max")},
        "inventory": inv, "properties": props, "images": imgs, "videos": vids}
    os.makedirs(os.path.join(GT, str(sid)), exist_ok=True)
    ed.jsave(os.path.join(GT, str(sid), "source.json"), src)
    print(f"{sid}: {len(imgs)} görsel, {len(vids)} video, {len(inv['products'])} varyant -> {d}")
    print("Başlık:", html.unescape(L["title"]))


def check_gold(g):
    errs = []
    t, tags, desc = g.get("title", ""), g.get("tags", []), g.get("description", "")
    if not t.lower().startswith("gold plated "):
        errs.append("başlık 'Gold Plated ' ile başlamalı")
    if len(t) > 140:
        errs.append(f"başlık {len(t)} > 140")
    if len(tags) != 13 or len(set(tags)) != 13:
        errs.append(f"etiket sayısı {len(tags)} (13 benzersiz olmalı)")
    for x in tags:
        if len(x) > 20 or not re.fullmatch(r"[A-Za-z0-9 '\-]+", x):
            errs.append(f"geçersiz etiket: {x!r}")
    text = (t + " " + desc + " " + " ".join(tags)).lower()
    for f in FORBIDDEN:
        if f in text:
            errs.append(f"yasak ifade: {f}")
    if "micro gold plat" not in desc.lower():
        errs.append("açıklamada 'micro gold plated/plating' geçmeli (D-002)")
    if "925 sterling silver" not in desc.lower():
        errs.append("açıklamada '925 sterling silver' geçmeli")
    return errs


def load(sid):
    d = os.path.join(GT, str(sid))
    src = ed.jload(os.path.join(d, "source.json"))
    g = ed.jload(os.path.join(d, "gold.json"))
    cover = os.path.join(MEDIA, str(sid), "cover_gold.jpg")
    return d, src, g, (cover if os.path.isfile(cover) else None)


def readback(c, lid, src, g, n_img):
    L = c.ok("GET", f"/listings/{lid}?includes=Images,Videos")
    inv = c.ok("GET", f"/listings/{lid}/inventory")
    sp = lambda i: sorted((p["sku"], tuple(v["values"][0] for v in p["property_values"]),
                           round(p["offerings"][0]["price"]["amount"] / p["offerings"][0]["price"]["divisor"], 2))
                          for p in i["products"])
    checks = {"state_draft": L["state"] in ("draft", "inactive"),
              "title": html.unescape(L["title"]) == g["title"],
              "tags_13": sorted(L["tags"]) == sorted(g["tags"]),
              "section": L["shop_section_id"] == src["listing"]["shop_section_id"],
              "images": len(L.get("images") or []) == n_img,
              "video": len(L.get("videos") or []) >= 1,
              "inventory_same_as_silver": sp(inv) == sp(src["inventory"])}
    return {"listing_id": lid, "read_at": ed.now(), "state": L["state"], "images": len(L.get("images") or []),
            "videos": len(L.get("videos") or []), "checks": checks, "all_ok": all(checks.values())}


def update_queue(sid, **kw):
    qp = os.path.join(GT, "GOLD_TWIN_QUEUE.json")
    q = ed.jload(qp)
    for m in q["missing"]:
        if m["silver_id"] == int(sid):
            m.update(kw)
    ed.jsave(qp, q)


def create(sid, dry):
    d, src, g, cover = load(sid)
    errs = check_gold(g)
    nvar = len({v["property_name"] for p in src["inventory"]["products"] for v in p["property_values"]})
    if nvar > 2:
        errs.append(f"{nvar} varyasyon: API envanteri yazamaz (409) -> Samet panelde kopyalasın, sonra 'fill'")
    mdir = os.path.join(MEDIA, str(sid))
    order = os.path.join(d, "order.json")  # isteğe bağlı: ["cover_gold.jpg","img_03.jpg","raw_01.jpg",...] (medya klasöründeki adlar)
    if os.path.isfile(order):
        imgs = [os.path.join(mdir, n) for n in ed.jload(order)]
    else:
        imgs = src["images"][:]
        if cover:
            imgs = [cover] + imgs
        if len(imgs) > 20:
            imgs = [cover] + src["images"][1:20]  # gümüş kapak düşer, sınır 20
    if len(imgs) > 20:
        errs.append(f"görsel {len(imgs)} > 20")
    raw_vid = os.path.join(mdir, "video_raw.mp4")  # gümüş ilanda video yoksa Drive'dan ham video
    if not src["videos"] and os.path.isfile(raw_vid):
        src["videos"] = [raw_vid]
    if not src["videos"]:
        errs.append("video yok (gümüş ilanda da yok): Drive ham videosunu video_raw.mp4 olarak koy")
    missing = [p for p in imgs + src["videos"][:1] if not os.path.isfile(p)]
    if missing:
        errs.append(f"yerel dosya yok: {missing}")
    sl = src["listing"]
    body = {"quantity": sl["quantity"], "title": g["title"], "description": g["description"],
            "price": min(o["price"]["amount"] / o["price"]["divisor"]
                         for p in src["inventory"]["products"] for o in p["offerings"]),
            "who_made": sl["who_made"], "when_made": sl["when_made"], "taxonomy_id": sl["taxonomy_id"],
            "shipping_profile_id": sl["shipping_profile_id"], "return_policy_id": sl["return_policy_id"],
            "readiness_state_id": src["inventory"]["products"][0]["offerings"][0]["readiness_state_id"],
            "tags": ",".join(g["tags"]), "should_auto_renew": "true", "is_taxable": "true",
            "type": "physical", "is_supply": "false"}
    if sl.get("shop_section_id"):
        body["shop_section_id"] = sl["shop_section_id"]
    print(json.dumps({"silver_id": sid, "title": g["title"], "images": len(imgs), "cover_gold": bool(cover),
                      "video": bool(src["videos"]), "variants": len(src["inventory"]["products"]),
                      "errors": errs}, ensure_ascii=False, indent=1))
    if errs:
        sys.exit("Taslak oluşturulmadı.")
    if dry:
        return
    c = ed.Client()
    for L in all_listings(c):
        if L["title"].strip().lower() == g["title"].strip().lower():
            sys.exit(f"Mükerrer: aynı başlık {L['state']} ilanında {L['id']}")
    L = c.ok("POST", f"/shops/{SHOP}/listings", data=body)
    lid = L["listing_id"]
    update_queue(sid, status="DRAFT_CREATING", gold_id=lid)
    print("Taslak:", lid)
    for rank, p in enumerate(imgs, 1):
        with open(p, "rb") as f:
            c.ok("POST", f"/shops/{SHOP}/listings/{lid}/images",
                 files={"image": (os.path.basename(p), f, "image/jpeg")}, data={"rank": rank})
    if src["videos"]:
        with open(src["videos"][0], "rb") as f:
            c.ok("POST", f"/shops/{SHOP}/listings/{lid}/videos",
                 files={"video": ("video.mp4", f, "video/mp4")}, data={"name": "video.mp4"})
    inv = src["inventory"]
    body_inv = {"products": [{"sku": p["sku"],
                              "property_values": [{k: v[k] for k in ("property_id", "property_name", "value_ids",
                                                                       "values", "scale_id") if v.get(k) is not None}
                                                  for v in p["property_values"]],
                              "offerings": [{"price": o["price"]["amount"] / o["price"]["divisor"],
                                             "quantity": o["quantity"], "is_enabled": o["is_enabled"],
                                             "readiness_state_id": o["readiness_state_id"]} for o in p["offerings"]]}
                             for p in inv["products"]],
                "price_on_property": inv["price_on_property"], "quantity_on_property": inv["quantity_on_property"],
                "sku_on_property": inv["sku_on_property"]}
    c.ok("PUT", f"/listings/{lid}/inventory", json=body_inv)
    for p in src["properties"]:
        data = {"value_ids": ",".join(map(str, p["value_ids"])), "values": ",".join(p["values"])}
        if p.get("scale_id"):
            data["scale_id"] = p["scale_id"]
        c.ok("PUT", f"/shops/{SHOP}/listings/{lid}/properties/{p['property_id']}", data=data)
    rb = readback(c, lid, src, g, len(imgs))
    rb["cover_gold"] = bool(cover)
    ed.jsave(os.path.join(d, "READBACK.json"), rb)
    update_queue(sid, status=("DRAFT" if rb["all_ok"] else "DRAFT_CHECK") + ("" if cover else "_NO_COVER"),
                 gold_id=lid)
    print("Geri okuma:", json.dumps(rb["checks"], ensure_ascii=False), "| TAMAM" if rb["all_ok"] else "| SORUN VAR")


def fill(sid, cid):
    d, src, g, cover = load(sid)
    errs = check_gold(g)
    if errs:
        sys.exit("Durdu: " + "; ".join(errs))
    c = ed.Client()
    L = c.ok("GET", f"/listings/{cid}?includes=Images")
    if L["state"] not in ("draft", "inactive"):
        sys.exit(f"{cid} durumu {L['state']}: yalnız draft/inactive kopya doldurulur.")
    if base_key(L["title"]) != base_key(src["listing"]["title"]):
        sys.exit(f"{cid} bu ürünün kopyası görünmüyor: {L['title']}")
    c.ok("PATCH", f"/shops/{SHOP}/listings/{cid}",
         data={"title": g["title"], "description": g["description"], "tags": ",".join(g["tags"])})
    n = len(L.get("images") or [])
    if cover:
        if n >= 20:
            sys.exit("Kopyada 20 görsel var; kapak eklenemedi (metin yazıldı).")
        with open(cover, "rb") as f:
            c.ok("POST", f"/shops/{SHOP}/listings/{cid}/images",
                 files={"image": ("cover_gold.jpg", f, "image/jpeg")}, data={"rank": 1})
        n += 1
    rb = readback(c, cid, src, g, n)
    rb["cover_gold"] = bool(cover)
    ed.jsave(os.path.join(d, "READBACK.json"), rb)
    update_queue(sid, status=("DRAFT" if rb["all_ok"] else "DRAFT_CHECK") + ("" if cover else "_NO_COVER"),
                 gold_id=int(cid))
    print("Geri okuma:", json.dumps(rb["checks"], ensure_ascii=False), "| TAMAM" if rb["all_ok"] else "| SORUN VAR")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "scan":
        scan()
    elif a[0] == "fetch":
        fetch(int(a[1]))
    elif a[0] == "create":
        create(int(a[1]), "--dry-run" in a)
    elif a[0] == "fill":
        fill(int(a[1]), int(a[2]))
    else:
        sys.exit(__doc__)
