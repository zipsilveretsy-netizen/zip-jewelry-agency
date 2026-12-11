#!/usr/bin/env python3
"""ZIP-07 — Güncel USD/TRY kuru (D-019). Etsy fiyatı (TL) = Sheet Y × 2 × kur.
  fx_rate.py            # kuru çek, operations/FX_RATE.json'a yaz, yazdır
  fx_rate.py --show     # kayıtlı kuru yazdır (ağ yok)
Kaynak sırası: 1) ECB referans kuru (api.frankfurter.dev)  2) open.er-api.com (yedek).
TCMB (tcmb.gov.tr) bu ağdan erişilemedi (2026-12-11); erişilirse birincil yapılabilir — Samet kararı.
Kayıt her çağrıda .bak → .tmp → taşı ile güvenli yazılır (CLAUDE.md 11b).
"""
import json, sys, pathlib, shutil, urllib.request, datetime
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "operations/FX_RATE.json"
SOURCES = [
    ("ECB reference (frankfurter.dev)", "https://api.frankfurter.dev/v1/latest?base=USD&symbols=TRY",
     lambda d: (d["rates"]["TRY"], d["date"])),
    ("open.er-api.com", "https://open.er-api.com/v6/latest/USD",
     lambda d: (d["rates"]["TRY"], d["time_last_update_utc"])),
]

def fetch():
    errs = []
    for name, url, parse in SOURCES:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "zip-agency-fx/1.0"})
            with urllib.request.urlopen(req, timeout=40) as r:
                rate, as_of = parse(json.loads(r.read().decode("utf-8")))
            return {"pair": "USD/TRY", "rate": float(rate), "source": name, "source_as_of": str(as_of),
                    "fetched_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}
        except Exception as e:  # noqa: BLE001
            errs.append(f"{name}: {e}")
    sys.exit("KUR ALINAMADI → fiyat girilmez:\n" + "\n".join(errs))

def save(rec):
    if OUT.exists():
        shutil.copyfile(OUT, OUT.with_suffix(".json.bak"))
    tmp = OUT.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(OUT)

def load():
    return json.loads(OUT.read_text(encoding="utf-8"))

if __name__ == "__main__":
    rec = load() if "--show" in sys.argv else fetch()
    if "--show" not in sys.argv:
        save(rec)
    print(f"USD/TRY = {rec['rate']}  ({rec['source']}, kaynak tarihi {rec['source_as_of']}, alındı {rec['fetched_at']})")
