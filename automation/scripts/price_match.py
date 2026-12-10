#!/usr/bin/env python3
"""ZIP-07 — Varyant ↔ fiyat eşleştirme (D-003: Etsy fiyatı = Sheet Y × 2, yuvarlama yok).
  price_match.py <slug>
Eşleştirme SKU son ekine değil, Sheet H (Varyant) sütununa dayanır.
"""
import json, sys, pathlib
from decimal import Decimal
ROOT = pathlib.Path(__file__).resolve().parents[2]
MULT = Decimal("2")  # D-003

def etsy_price(y):
    if not isinstance(y, (int, float)): return None
    return float(Decimal(str(y)) * MULT)  # yuvarlama yok

if __name__ == "__main__":
    reg = json.loads((ROOT / "operations/PRODUCT_REGISTRY.json").read_text(encoding="utf-8"))
    p = next((x for x in reg["products"] if x["slug"] == sys.argv[1]), None)
    if not p: sys.exit("Ürün yok")
    s = p["price_suggested_usd"]
    print(f"Ürün: {p['name_tr']} (sheet satır {p['sheet_rows']}) — kural D-003: Etsy = Y × 2")
    print(f"{'Etsy varyantı':<26}{'Sheet Y':>10}{'ETSY FİYATI':>14}")
    out = {}
    for k, label in (("925_silver", "925 Sterling Silver"), ("micro_gold_plated", "Micro Gold Plated")):
        out[k] = etsy_price(s[k]); print(f"{label:<26}{str(s[k]):>10}{str(out[k]):>14}")
    errs = []
    if None in out.values(): errs.append("Y boş/geçersiz → Etsy fiyatı hesaplanamaz, firma sahibine sor")
    elif out["925_silver"] >= out["micro_gold_plated"]: errs.append("925 fiyatı ≥ Micro Gold fiyatı — olası ters eşleşme")
    for v, sku in p["skus"].items():
        suf = (sku or "").split("-")[-1].upper()
        if (suf == "GOLD" and v.startswith("925")) or (suf == "925" and "Altın" in v):
            errs.append(f"SKU uyarısı: {sku} ↔ {v} (SKU'ya güvenme)")
    print("\n".join("! " + e for e in errs) or "Eşleşme kontrolü: GEÇTİ")
    sys.exit(1 if errs else 0)
