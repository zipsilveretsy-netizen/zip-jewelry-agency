# ZIP-TASK-01 — Daily Product Production · 2026-12-27
- Üretim başlangıç/bitiş: 06:13 / 06:25 (+03:00) · Hedef 3–4 · Hazırlanan: 0 · Etsy Draft: 0
- Ön koşullar: Python 3.12.8 ✅ · `etsy_api.py whoami` HTTP 200 ✅ (aktif ilan 195) · ETSY_LIVE_LOCK boş ✅ · Kur USD/TRY 51.604 (ECB/frankfurter, kaynak 2026-12-24) ✅
- Sheet (`sheet_scan.py --download`): son satır 229, tümü sarı → **uygun aday yok** (D-048 dini öncelik uygulanacak aday da yok). `sheet_mark_candidates.py`: boyanacak satır 0.
- Eksik kaynak nedeniyle bekleyen: yok.

## Adım 0 — Yayın tespiti (API salt okuma, 10 GET)
- Active doğrulandı → registry `SHEET_MARKED` (Sheet 210–221 zaten sarı, 2026-12-26 Samet talimatı): Medusa Efsanesi 4648991030 · Keskin Balta Kolye 4648975286 · Tutsak Kolye 4648975166 · Venus ve Apollo 4649002249 · Kara Krater 4648997710 · Kırık Taht 4649008715.
- **Taslakta bekleyen (Etsy'de draft):** Viking Mühür 4649012073 · Joker Mühür 4649015501 · Ejderha Derisi 4649019041 · Ejderha Pulu 4649014522. Sheet 222–229 bunlara rağmen sarı (2026-12-26 "taslak istisnası", Samet talimatı). Dördünde DRAFT_READBACK all_ok=true, ChatGPT kapak (D-040) var, 10 dil çevirisi 2026-12-26'da yapıldı (CHANGELOG).
- Sheet'e yazma: yok. Etsy yazma: yok. Drive: yok. Chrome: kullanılmadı.

## Hatalar
- `sheet_scan.py` dosya argümansız çağrılınca IndexError veriyor (yalnız `--download` ile çalışıyor) — küçük araç hatası.
- QC tetiklemesi: production_end yok (taslak üretilmedi) → zip-task-02-qc bugün iş bulmaz.
