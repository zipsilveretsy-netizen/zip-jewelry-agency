#!/usr/bin/env python3
"""ZIP-02 / ZIP-00 — Google Sheets 'Ürünler' SALT OKUMA tarayıcısı.

Kullanım:
  python3 automation/scripts/sheet_scan.py --download          # sheet'i xlsx olarak indirir (backups/sheet-snapshots)
  python3 automation/scripts/sheet_scan.py <dosya.xlsx> [--json]

Ne yapar:
  * Sayfa1 satırlarını değer + ARKA PLAN RENGİ ile okur (sarı = Etsy'ye eklenmiş).
  * Örnek / boş / linksiz satırları atlar.
  * Aynı linke sahip iki satırı (925 + Mikro Altın) tek ürün olarak gruplar.
  * SKU-varyant çelişkisi, eksik SKU, eksik fiyat, şüpheli birim gibi veri sorunlarını raporlar.
  * Sheet'e HİÇBİR ŞEY YAZMAZ.
"""
import sys, json, re, datetime, urllib.request, pathlib

SHEET_ID = "1XWa05cFdsSm5gU4LZgmoBx7mpD-gG4Rg4xiHka1cpa8"
ROOT = pathlib.Path(__file__).resolve().parents[2]
YELLOW = {"FFFFFF00", "00FFFF00"}
COLS = "A B C D E F G H I J K L M N O P Q R S T U V W X Y".split()
NAMES = ["link", "name", "sku", "depth_cm", "width_mm", "height_cm", "weight_g", "variant",
         "silver_cost", "plating_cost", "packaging", "shipping", "total_product_cost",
         "listing_fee", "transaction_fee", "payment_fee", "regulatory_fee", "offsite_ads",
         "etsy_ads_share", "other_fees", "total_fees", "total_cost", "net_profit", "net_margin",
         "suggested_price_usd"]
SILVER, GOLD = "925 Ayar Gümüş", "Mikro Altın Kaplama"


def download():
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=xlsx"
    out = ROOT / "backups/sheet-snapshots" / f"urunler_{datetime.date.today()}.xlsx"
    urllib.request.urlretrieve(url, out)
    return out


def clean(v):
    if v is None: return None
    if isinstance(v, str):
        v = v.strip()
        if v in ("", "-", "--", "—"): return None
    return v


def is_measure_valid(v):
    return v is not None and bool(re.search(r"\d", str(v)))


def scan(path):
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True)["Sayfa1"]
    rows = []
    for r in range(2, ws.max_row + 1):
        cells = [ws.cell(r, i + 1) for i in range(25)]
        d = {n: clean(c.value) for n, c in zip(NAMES, cells)}
        if not d["link"] and not d["name"]:
            continue
        fills = {c.fill.fgColor.rgb for c in cells if c.fill and c.fill.fill_type}
        d["row"] = r
        d["yellow"] = bool(fills & YELLOW)
        d["fills"] = sorted(str(f) for f in fills)
        rows.append(d)

    products, order = {}, []
    for d in rows:
        link = (d["link"] or "").strip()
        if not link.startswith("http"):
            d["skip_reason"] = "örnek/linksiz satır"
            continue
        key = link.split("?")[0].rstrip("/")
        if key not in products:
            products[key] = {"link": key, "rows": []}
            order.append(key)
        products[key]["rows"].append(d)

    out = []
    for key in order:
        p = products[key]
        rs = p["rows"]
        issues = []
        yellow = [x["yellow"] for x in rs]
        if len(set(yellow)) > 1: issues.append("Satırların sarı durumu tutarsız")
        variants = [x["variant"] for x in rs]
        if sorted(v or "" for v in variants) != sorted([SILVER, GOLD]):
            issues.append(f"Varyant seti beklenen 925+Mikro Altın değil: {variants}")
        for x in rs:
            sku = (x["sku"] or "")
            if not sku: issues.append(f"Satır {x['row']}: SKU boş")
            else:
                suf = sku.strip().split("-")[-1].upper()
                if suf == "GOLD" and x["variant"] == SILVER or suf == "925" and x["variant"] == GOLD:
                    issues.append(f"Satır {x['row']}: SKU son eki ({sku.strip()}) ile varyant ({x['variant']}) çelişiyor")
            if x["suggested_price_usd"] in (None, "") or isinstance(x["suggested_price_usd"], str):
                issues.append(f"Satır {x['row']}: Önerilen fiyat (Y) boş/geçersiz")
            for col, unit in (("depth_cm", "cm"), ("height_cm", "cm")):
                v = x[col]
                if v is not None and re.search(r"mm", str(v), re.I):
                    issues.append(f"Satır {x['row']}: {col} sütunu cm tanımlı ama değer '{v}' (mm yazılmış)")
            w = x["width_mm"]
            if w is not None and re.fullmatch(r"\s*[\d.,]+\s*m\s*", str(w)):
                issues.append(f"Satır {x['row']}: genişlik '{w}' — 'm' birimi şüpheli (mm olabilir)")
        names = {(x["name"] or "").strip() for x in rs}
        if len(names) > 1: issues.append(f"Ürün adı satırlar arasında farklı: {names}")
        silver = next((x for x in rs if x["variant"] == SILVER), None)
        gold = next((x for x in rs if x["variant"] == GOLD), None)
        sp = lambda x: round(x["suggested_price_usd"], 2) if x and isinstance(x["suggested_price_usd"], (int, float)) else None
        f = rs[0]
        out.append({
            "name_tr": (f["name"] or "").strip(), "link": key, "slug": key.rstrip("/").split("/")[-1],
            "sheet_rows": [x["row"] for x in rs], "yellow": all(yellow),
            "skus": {x["variant"]: (x["sku"] or "").strip() or None for x in rs},
            "measures_raw": {k: f[k] for k in ("depth_cm", "width_mm", "height_cm", "weight_g")},
            "measures_valid": {k: is_measure_valid(f[k]) for k in ("depth_cm", "width_mm", "height_cm", "weight_g")},
            "suggested_price_usd": {"925_silver": sp(silver), "micro_gold_plated": sp(gold)},
            "issues": issues,
        })
    return out


def main():
    args = sys.argv[1:]
    path = download() if "--download" in args else (pathlib.Path([a for a in args if not a.startswith("--")][0]))
    res = scan(path)
    if "--json" in args:
        print(json.dumps(res, ensure_ascii=False, indent=2)); return
    print(f"Kaynak: {path}")
    nxt = None
    for p in res:
        st = "SARI (Etsy'de)" if p["yellow"] else "BOYANMAMIŞ"
        if not p["yellow"] and nxt is None: nxt = p
        print(f"- [{st}] satır {p['sheet_rows']} {p['name_tr']} | 925 ${p['suggested_price_usd']['925_silver']} / Gold ${p['suggested_price_usd']['micro_gold_plated']}")
        for i in p["issues"]: print(f"    ! {i}")
    print("\nSıradaki boyanmamış ürün:", nxt["name_tr"] if nxt else "YOK", nxt["sheet_rows"] if nxt else "")
    print("NOT: Etsy'de canlı/taslak mükerrer kontrolü ayrıca yapılmalıdır (K03).")


if __name__ == "__main__":
    main()
