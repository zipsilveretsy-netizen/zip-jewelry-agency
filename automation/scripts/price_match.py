#!/usr/bin/env python3
"""ZIP-07 — Varyant ↔ fiyat eşleştirme kontrolü (SKU son ekine değil, H sütununa dayanır).
  price_match.py <slug>
PRODUCT_REGISTRY.json içinden önerilen ve onaylı fiyatları okur, Etsy varyant alanlarına girilecek tabloyu üretir.
"""
import json, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
reg = json.loads((ROOT / "operations/PRODUCT_REGISTRY.json").read_text(encoding="utf-8"))
p = next((x for x in reg["products"] if x["slug"] == sys.argv[1]), None)
if not p: sys.exit("Ürün yok")
s, a = p["price_suggested_usd"], p["price_approved_usd"]
print(f"Ürün: {p['name_tr']} (sheet satır {p['sheet_rows']})")
print(f"{'Etsy varyantı':<28}{'Önerilen (Y)':>14}{'ONAYLI':>12}")
for k, label in (("925_silver", "925 Sterling Silver"), ("micro_gold_plated", "Micro Gold Plated")):
    print(f"{label:<28}{str(s[k]):>14}{str(a[k]):>12}")
errs = []
if None in a.values(): errs.append("Onaylı fiyat yok → Etsy'ye fiyat GİRİLEMEZ (PRICE_REVIEW)")
if all(isinstance(v, (int, float)) for v in a.values()) and a["925_silver"] >= a["micro_gold_plated"]:
    errs.append("925 fiyatı ≥ Micro Gold fiyatı — olası ters eşleşme")
for sku_variant, sku in p["skus"].items():
    suf = (sku or "").split("-")[-1].upper()
    if (suf == "GOLD" and sku_variant.startswith("925")) or (suf == "925" and "Altın" in sku_variant):
        errs.append(f"SKU uyarısı: {sku} ↔ {sku_variant} (SKU'ya güvenme)")
print("\n".join("! " + e for e in errs) or "Eşleşme kontrolü: GEÇTİ")
sys.exit(1 if errs else 0)
