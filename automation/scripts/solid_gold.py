"""D-055: yüzük ilanlarına 14K / 18K / 24K Solid Gold varyantı ekler (resmi Etsy API).

Fiyat (TL) = gümüş ağırlık × yoğunluk × gram fiyatı × 1,30 ÷ 0,50 ÷ 0,85  (tam TL)
  yoğunluk: 14K 1,26 · 18K 1,50 · 24K 1,86   gram: 14K 4.680 · 18K 6.000 · 24K 8.000 (24K = 8.000 TL, Samet)
Ağırlık ilan açıklamasındaki "Weight: approx. N g" satırından okunur (Sheet'ten gelen değer); yoksa ilan atlanır.

Kullanım (automation/scripts içinden):
  python solid_gold.py queue              -> operations/solid_gold/QUEUE.json (aktif yüzükler, ürün başına 1 ilan)
  python solid_gold.py next [N]           -> sıradaki N ilan
  python solid_gold.py apply <id> [--dry] -> varyant + açıklama bloğu, geri okuma, STATUS.json

Kurallar: mevcut değerler/ölçüler/sıra ve gümüş-kaplama fiyatları DEĞİŞMEZ (geri okumada doğrulanır).
Yalnız 2 varyasyonlu yüzükler (Ring size × Material & Finish, fiyat Material'a bağlı). Satış almış
ilanın İngilizce metnine dokunulmaz (ETSY_SPEED_RULES 12) — yalnız varyant eklenir.
JSON yazımı .bak -> .tmp -> taşı (11b).
"""
import json, os, re, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_api as E  # noqa: E402

SHOP = 69025182
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIR = os.path.join(ROOT, "operations", "solid_gold")
QUEUE = os.path.join(DIR, "QUEUE.json")
STATUS = os.path.join(DIR, "STATUS.json")
KARATS = ["14K", "18K", "24K"]
DENS = {"14K": 1.26, "18K": 1.50, "24K": 1.86}
GRAM = {"14K": 4680, "18K": 6000, "24K": 8000}
LABOR, COUPON, FEES = 1.30, 0.50, 0.85
NAME = {k: f"{k} Solid Gold" for k in KARATS}
MAT = 513
OLD_BLOCK = re.compile(r"SOLID GOLD ON REQUEST\n[^\n]*")
OLD_CUSTOM = re.compile(r"\n*Would you like this design crafted in solid gold\?.*?custom quotation before proceeding\.", re.S)
NEW_BLOCK = ("SOLID GOLD OPTIONS\nThis design is also available in 14K, 18K and 24K solid gold. Choose it from the "
             "Material & Finish menu. Solid gold pieces are made to order with the same production time. A solid gold "
             "piece weighs more than the silver version. For custom requests, send us a message.")


def fix_desc(d):
    d = OLD_BLOCK.sub(NEW_BLOCK, d, count=1)
    if NEW_BLOCK in d:
        d = OLD_CUSTOM.sub("", d, count=1)
    else:
        d = OLD_CUSTOM.sub("\n\n" + NEW_BLOCK, d, count=1)
    return d


def price(w, k):
    return round(w * DENS[k] * GRAM[k] * LABOR / COUPON / FEES)


def weight(desc):
    m = re.search(r"Weight:\s*(?:approx\.|ca\.)?\s*([\d]+(?:[.,]\d+)?)\s*g\b", desc or "")
    return float(m.group(1).replace(",", ".")) if m else None


def jload(p, d):
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else d


def jsave(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.isfile(p):
        shutil.copy2(p, p + ".bak")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def get(s, path, **kw):
    r = s.get(E.API + path, timeout=60, **kw)
    if r.status_code == 429:
        sys.exit("KIRMIZI: 429 — dur, Samet'e bildir.")
    r.raise_for_status()
    return r.json()


def active(s):
    out, off = [], 0
    while True:
        r = get(s, f"/shops/{SHOP}/listings", params={"state": "active", "limit": 100, "offset": off})
        out += r["results"]; off += 100
        if off >= r["count"]:
            return out
        time.sleep(1)


def sold_ids(s):
    ids, off = set(), 0
    while True:
        r = get(s, f"/shops/{SHOP}/receipts", params={"limit": 100, "offset": off})
        for o in r["results"]:
            for t in o.get("transactions", []):
                ids.add(t["listing_id"])
        off += 100
        if off >= r["count"]:
            return ids


def cmd_queue():
    s = E.session()
    L = active(s)
    gq = jload(os.path.join(ROOT, "operations", "gold_twins", "GOLD_TWIN_QUEUE.json"), {})
    silver_with_gold = {sid for p in gq.get("paired", []) for sid in p.get("silver", [])}
    rings = [x for x in L if re.search(r"\bRing\b", x["title"]) and "Necklace" not in x["title"] and "Bracelet" not in x["title"]]
    ring_ids = {y["listing_id"] for y in rings}
    twin = {sid: p.get("gold", []) for p in gq.get("paired", []) for sid in p.get("silver", [])}
    # gümüş ilanın aktif altın ikizi varsa ikiz alınır, gümüş atlanır; yoksa gümüş ilan alınır
    pick = [x for x in rings if not any(g in ring_ids for g in twin.get(x["listing_id"], []))]
    pick.sort(key=lambda x: -(x.get("views") or 0) - 20 * (x.get("num_favorers") or 0))
    st = jload(STATUS, {"done": {}, "skip": {}})
    q = [{"listing_id": x["listing_id"], "title": x["title"][:80], "views": x.get("views"),
          "status": "DONE" if str(x["listing_id"]) in st["done"] else "PENDING"} for x in pick]
    jsave(QUEUE, {"built_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "rings_active": len(rings), "items": q})
    print("aktif yüzük:", len(rings), "| kuyruk (ürün başına 1):", len(q), "| bekleyen:", sum(i["status"] == "PENDING" for i in q))


def cmd_next(n):
    q = jload(QUEUE, {"items": []})["items"]
    st = jload(STATUS, {"done": {}, "skip": {}})
    for i in [i for i in q if str(i["listing_id"]) not in st["done"] and str(i["listing_id"]) not in st["skip"]][:n]:
        print(i["listing_id"], i["title"])


def cmd_apply(lid, dry):
    s = E.session()
    st = jload(STATUS, {"done": {}, "skip": {}})
    L = get(s, f"/listings/{lid}")
    if L["shop_id"] != SHOP or L["state"] != "active":
        sys.exit(f"Atla: ilan aktif değil / başka mağaza ({L['state']})")
    inv = get(s, f"/listings/{lid}/inventory")
    names = sorted({pv["property_name"] for p in inv["products"] for pv in p["property_values"]})
    if names != ["Material & Finish", "Ring size"] or inv["price_on_property"] != [MAT]:
        st["skip"][str(lid)] = f"yapı uygun değil: {names} / {inv['price_on_property']}"
        if not dry: jsave(STATUS, st)
        sys.exit(st["skip"][str(lid)])
    mats = []
    for p in inv["products"]:
        for pv in p["property_values"]:
            if pv["property_id"] == MAT and pv["values"][0] not in mats:
                mats.append(pv["values"][0])
    if any("Solid Gold" in m for m in mats):
        st["done"][str(lid)] = st["done"].get(str(lid)) or {"note": "zaten var"}
        if not dry: jsave(STATUS, st)
        sys.exit("Zaten Solid Gold var — atlandı.")
    w = weight(L["description"])
    if not w:
        st["skip"][str(lid)] = "açıklamada ağırlık yok (uydurma yok)"
        if not dry: jsave(STATUS, st)
        sys.exit(st["skip"][str(lid)])
    prices = {k: price(w, k) for k in KARATS}
    old = {}
    products, sizes = [], []
    for p in inv["products"]:
        pv = [{k: v[k] for k in ("property_id", "property_name", "value_ids", "values", "scale_id") if v.get(k) is not None} for v in p["property_values"]]
        o = p["offerings"][0]
        key = tuple(v["values"][0] for v in p["property_values"])
        old[key] = o["price"]["amount"] / o["price"]["divisor"]
        products.append({"sku": p["sku"], "property_values": pv,
                         "offerings": [{"price": old[key], "quantity": o["quantity"], "is_enabled": o["is_enabled"],
                                        "readiness_state_id": o["readiness_state_id"]}]})
        size_pv = [v for v in p["property_values"] if v["property_id"] != MAT][0]
        mat_v = [v for v in p["property_values"] if v["property_id"] == MAT][0]["values"][0]
        if mat_v == mats[0]:
            sizes.append((size_pv, p["sku"], o))
    for k in KARATS:
        for size_pv, sku, o in sizes:
            spv = {kk: size_pv[kk] for kk in ("property_id", "property_name", "value_ids", "values", "scale_id") if size_pv.get(kk) is not None}
            products.append({"sku": sku, "property_values": [spv, {"property_id": MAT, "property_name": "Material & Finish", "values": [NAME[k]]}],
                             "offerings": [{"price": float(prices[k]), "quantity": o["quantity"], "is_enabled": True,
                                            "readiness_state_id": o["readiness_state_id"]}]})
    sold = lid in sold_ids(s)
    new_desc = None
    if not sold and (OLD_BLOCK.search(L["description"]) or OLD_CUSTOM.search(L["description"])):
        new_desc = fix_desc(L["description"])
    print(f"{lid} | ağırlık {w} g | mevcut {len(inv['products'])} ürün, {len(mats)} materyal, {len(sizes)} ölçü | "
          f"yeni toplam {len(products)} | fiyat {prices} | metin: {'güncellenecek' if new_desc else ('SATIŞLI, dokunulmaz' if sold else 'blok yok')}")
    if dry:
        return
    body = {"products": products, "price_on_property": [MAT], "quantity_on_property": inv["quantity_on_property"],
            "sku_on_property": inv["sku_on_property"], "readiness_state_on_property": inv.get("readiness_state_on_property") or []}
    r = s.put(E.API + f"/listings/{lid}/inventory", json=body, timeout=120)
    if r.status_code != 200:
        st["skip"][str(lid)] = f"PUT {r.status_code}: {r.text[:200]}"
        jsave(STATUS, st)
        sys.exit(st["skip"][str(lid)])
    time.sleep(3)
    inv2 = get(s, f"/listings/{lid}/inventory")
    errs = []
    got = {}
    for p in inv2["products"]:
        o = p["offerings"][0]
        got[tuple(v["values"][0] for v in p["property_values"])] = o["price"]["amount"] / o["price"]["divisor"]
    for kk, v in old.items():
        if abs(got.get(kk, -1) - v) > 0.01:
            errs.append(f"eski fiyat değişti {kk}: {v} -> {got.get(kk)}")
    for k in KARATS:
        vals = {v for kk, v in got.items() if NAME[k] in kk}
        if vals != {float(prices[k])}:
            errs.append(f"{k} fiyat {vals} != {prices[k]}")
    if len(inv2["products"]) != len(products):
        errs.append(f"ürün sayısı {len(inv2['products'])} != {len(products)}")
    if new_desc and not errs:
        r = s.patch(E.API + f"/shops/{SHOP}/listings/{lid}", data={"description": new_desc}, timeout=60)
        if r.status_code != 200:
            errs.append(f"açıklama PATCH {r.status_code}")
        elif "SOLID GOLD OPTIONS" not in get(s, f"/listings/{lid}")["description"]:
            errs.append("açıklama geri okumada yok")
    rec = {"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "weight_g": w, "prices": prices, "products": len(inv2["products"]),
           "desc": "updated" if new_desc else ("sold-untouched" if sold else "no-block"), "errors": errs}
    if errs:
        st["skip"][str(lid)] = rec
    else:
        st["done"][str(lid)] = rec
    jsave(STATUS, st)
    print("GERİ OKUMA:", "TAMAM" if not errs else errs)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "queue":
        cmd_queue()
    elif a[0] == "next":
        cmd_next(int(a[1]) if len(a) > 1 else 20)
    elif a[0] == "apply":
        cmd_apply(int(a[1]), "--dry" in a)
    else:
        sys.exit(__doc__)
