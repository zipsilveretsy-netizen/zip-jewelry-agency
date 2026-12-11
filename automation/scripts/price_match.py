#!/usr/bin/env python3
"""ZIP-07 — Varyant ↔ fiyat eşleştirme.
D-003: Etsy fiyatı = Sheet Y × 2 (USD, yuvarlama yok).
D-019: Mağaza para birimi TL → Etsy'ye girilen fiyat = Y × 2 × güncel USD/TRY (fx_rate.py).
       Etsy TL alanı 2 ondalık kabul eder → yalnız son adımda kuruşa (ROUND_HALF_UP) yuvarlanır.
  price_match.py <slug>            # kuru operations/FX_RATE.json'dan alır (önce fx_rate.py çalıştır)
  price_match.py <slug> --usd      # yalnız USD (eski D-003 çıktısı)
Eşleştirme SKU son ekine değil, Sheet H (Varyant) sütununa dayanır.
"""
import json, sys, pathlib, datetime
from decimal import Decimal, ROUND_HALF_UP
ROOT = pathlib.Path(__file__).resolve().parents[2]
MULT = Decimal("2")  # D-003
FX_MAX_AGE_H = 36    # daha eski kur → fiyat girilmez

def etsy_price(y):
    if not isinstance(y, (int, float)): return None
    return float(Decimal(str(y)) * MULT)  # yuvarlama yok

def etsy_price_try(y, rate):
    if not isinstance(y, (int, float)): return None
    return float((Decimal(str(y)) * MULT * Decimal(str(rate))).quantize(Decimal("0.01"), ROUND_HALF_UP))

def load_fx():
    f = ROOT / "operations/FX_RATE.json"
    if not f.exists(): sys.exit("Kur kaydı yok → önce: python automation/scripts/fx_rate.py")
    fx = json.loads(f.read_text(encoding="utf-8"))
    age = datetime.datetime.now().astimezone() - datetime.datetime.fromisoformat(fx["fetched_at"])
    if age.total_seconds() > FX_MAX_AGE_H * 3600:
        sys.exit(f"Kur {age} önce alınmış (>{FX_MAX_AGE_H} sa) → fx_rate.py ile yenile")
    return fx

if __name__ == "__main__":
    reg = json.loads((ROOT / "operations/PRODUCT_REGISTRY.json").read_text(encoding="utf-8"))
    p = next((x for x in reg["products"] if x["slug"] == sys.argv[1]), None)
    if not p: sys.exit("Ürün yok")
    usd_only = "--usd" in sys.argv
    fx = None if usd_only else load_fx()
    s = p["price_suggested_usd"]
    print(f"Ürün: {p['name_tr']} (sheet satır {p['sheet_rows']}) — D-003: Y × 2" + ("" if usd_only else f" · D-019: × USD/TRY {fx['rate']} ({fx['source']}, {fx['source_as_of']})"))
    print(f"{'Etsy varyantı':<26}{'Sheet Y $':>10}{'Y×2 $':>10}" + ("" if usd_only else f"{'ETSY FİYATI TL':>16}"))
    out = {}; out_try = {}
    for k, label in (("925_silver", "925 Sterling Silver"), ("micro_gold_plated", "Micro Gold Plated")):
        out[k] = etsy_price(s[k])
        line = f"{label:<26}{str(s[k]):>10}{str(out[k]):>10}"
        if not usd_only:
            out_try[k] = etsy_price_try(s[k], fx["rate"]); line += f"{out_try[k]:>16,.2f}"
        print(line)
    errs = []
    if None in out.values(): errs.append("Y boş/geçersiz → Etsy fiyatı hesaplanamaz, firma sahibine sor")
    elif out["925_silver"] >= out["micro_gold_plated"]: errs.append("925 fiyatı ≥ Micro Gold fiyatı — olası ters eşleşme")
    for v, sku in p["skus"].items():
        suf = (sku or "").split("-")[-1].upper()
        if (suf == "GOLD" and v.startswith("925")) or (suf == "925" and "Altın" in v):
            errs.append(f"SKU uyarısı: {sku} ↔ {v} (SKU'ya güvenme)")
    print("\n".join("! " + e for e in errs) or "Eşleşme kontrolü: GEÇTİ")
    sys.exit(1 if errs else 0)
