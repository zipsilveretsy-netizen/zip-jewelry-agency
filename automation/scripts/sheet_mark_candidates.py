"""Sheet'te boyanmamış ama Etsy'de ACTIVE olan ürünleri bulur (D-020). Salt okuma; boyamaz.

Kullanım: python sheet_mark_candidates.py   (önce: python sheet_scan.py --download)
Eşleştirme registry'ye değil, Etsy ilan SKU'su ile Sheet ürün adına göre yapılır (registry'de ID'si
olmayan ürünler de yakalanır — 2026-12-15 dersi). Çıktı: boyanacak satırlar (1 tabanlı) ve
Sheets bağlayıcısı için repeatCell istekleri (yalnız arka plan rengi, A–Z, sarı {1,1,0}).
Satır kontrolü: ürün adı (B sütunu) eşleşen satırlar boyanır; yanlış linkle başka ürüne bağlanmış
satırlar (ör. satır 107) ada göre ayrılır.
"""
import glob
import html
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_api as E  # noqa: E402
import sheet_scan as S  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def norm(t):
    t = unicodedata.normalize("NFKD", (t or "").lower().replace("ı", "i"))
    return re.sub(r"[^a-z0-9]", "", t.encode("ascii", "ignore").decode())


def sku_base(sku):
    return norm(re.sub(r"-(925|gold)\s*$", "", (sku or "").strip(), flags=re.I))


def main():
    f = sorted(glob.glob(os.path.join(ROOT, "backups", "sheet-snapshots", "*.xlsx")), key=os.path.getmtime)[-1]
    import openpyxl
    ws = openpyxl.load_workbook(f, data_only=True)["Sayfa1"]
    s = E.session()
    active = {}
    off = 0
    while True:
        j = s.get(E.API + f"/shops/69025182/listings?state=active&limit=100&offset={off}").json()
        for L in j["results"]:
            for sku in L.get("skus") or []:
                active.setdefault(sku_base(sku), L["listing_id"])
        off += 100
        if off >= j["count"]:
            break
    rows, found = [], []
    for r in range(2, ws.max_row + 1):
        name = ws.cell(r, 2).value
        if not name or not str(ws.cell(r, 1).value or "").startswith("http"):
            continue
        fill = ws.cell(r, 1).fill
        yellow = fill and fill.fill_type and fill.fgColor.rgb in S.YELLOW
        if yellow:
            continue
        key = norm(name)
        lid = active.get(key) or active.get(sku_base(ws.cell(r, 3).value))
        if lid:
            rows.append(r)
            found.append({"row": r, "name": str(name).strip(), "listing_id": lid})
    req = [{"repeatCell": {"range": {"sheetId": 0, "startRowIndex": r - 1, "endRowIndex": r,
                                     "startColumnIndex": 0, "endColumnIndex": 26},
                           "cell": {"userEnteredFormat": {"backgroundColor": {"red": 1, "green": 1, "blue": 0}}},
                           "fields": "userEnteredFormat.backgroundColor"}} for r in rows]
    print(json.dumps({"snapshot": os.path.basename(f), "to_mark": found, "requests": req}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
