#!/usr/bin/env python3
"""ZIP-04/ZIP-05 — Etsy listeleme içeriği mekanik kontrolü.
Girdi: products/<slug>/05_CHATGPT_LISTING/listing.json
  {"title": "...", "tags": ["..",..], "description": "...", "attributes": {...}, "section": "..."}
Kontroller: başlık ≤15 kelime ve ≤140 karakter, tam 13 etiket, etiket ≤20 karakter, mükerrer etiket,
yasak/riskli ifadeler (solid gold yanlış kullanımı, garanti teslim, sertifika), çift birim (mm mm, g g), zorunlu bölümler.
Not: Etsy başlık karakter sınırı 140 olarak varsayılmıştır — resmî kaynaktan doğrulanmalı.
"""
import json, re, sys, pathlib
SECTIONS = ["THE STORY", "DETAILS", "CHOOSE YOUR FINISH", "SOLID GOLD ON REQUEST", "PRODUCTION & SHIPPING",
            "RETURNS & CANCELLATIONS", "CARE INSTRUCTIONS", "ABOUT ZIP JEWELRY"]
RISKY = [(r"\b(guaranteed?|garanti)\b.*\b(deliver|arrive|shipping)", "Teslim garantisi ifadesi"),
         (r"\b(14k|18k|22k|24k)\b(?!.*on request)", "Ayar altın ifadesi — yalnız 'on request' bölümünde olabilir"),
         (r"\bsolid gold\b", "solid gold geçiyor — yalnız SOLID GOLD ON REQUEST bölümünde olmalı"),
         (r"\b(certified|certificate|hallmarked)\b", "Sertifika/damga iddiası — doğrulanmadı"),
         (r"\b(\d+(?:\.\d+)?)\s*mm\s*mm\b|\b\d+\s*g(?:ram)?s?\s*g\b", "Çift birim"),
         (r"\bhypoallergenic\b|\bnickel[- ]free\b", "Sağlık iddiası — doğrulanmadı"),
         (r"\b(real|pure) gold\b", "Gerçek altın iddiası")]

def check(d, is_ring):
    res = []
    t = d.get("title", ""); words = len(t.split())
    res.append(("K17 Başlık ≤15 kelime", words <= 15, f"{words} kelime"))
    res.append(("Başlık ≤140 karakter", len(t) <= 140, f"{len(t)} karakter"))
    tags = d.get("tags", [])
    res.append(("K18 Tam 13 etiket", len(tags) == 13, f"{len(tags)} etiket"))
    long = [x for x in tags if len(x) > 20]
    res.append(("K19 Etiket ≤20 karakter", not long, ", ".join(f"{x}({len(x)})" for x in long) or "OK"))
    low = [x.lower().strip() for x in tags]
    res.append(("Mükerrer etiket yok", len(set(low)) == len(low), ""))
    desc = d.get("description", "")
    missing = [s for s in SECTIONS if s not in desc]
    if is_ring and "RING SIZE GUIDE" not in desc: missing.append("RING SIZE GUIDE")
    if not is_ring and "RING SIZE GUIDE" in desc: missing.append("(fazla) RING SIZE GUIDE — yüzük değil")
    res.append(("K20 Açıklama bölümleri", not missing, ", ".join(missing) or "OK"))
    hits = []
    solid = desc.split("SOLID GOLD ON REQUEST")
    scan_text = t + "\n" + solid[0] + ("\n" + solid[1].split("PRODUCTION & SHIPPING", 1)[-1] if len(solid) > 1 else "")
    for pat, msg in RISKY:
        if re.search(pat, scan_text, re.I): hits.append(msg)
    res.append(("K21 Riskli/doğrulanmamış iddia yok", not hits, "; ".join(hits) or "OK"))
    res.append(("Micro Gold Plated doğru adlandırılmış", "micro gold plated" in desc.lower(), ""))
    return res

if __name__ == "__main__":
    p = pathlib.Path(sys.argv[1]); d = json.loads(p.read_text(encoding="utf-8"))
    is_ring = "--ring" in sys.argv
    ok = True
    for name, passed, info in check(d, is_ring):
        ok &= passed; print(f"{'GEÇTİ' if passed else 'KALDI':6} {name} {info}")
    sys.exit(0 if ok else 1)
