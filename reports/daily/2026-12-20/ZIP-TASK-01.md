# ZIP-TASK-01 — Daily Product Production — 2026-12-20

- Tarih: 2026-12-20 · Hedef: 3–4 Draft (D-029)
- Üretim başlangıç: 06:12 · bitiş: 06:25 (üretim yapılmadı)
- Hazırlanan: 0 · Etsy Draft: 0 · Eksik kaynak nedeniyle bekleyen: 0
- QC başlangıç saati: — (production_end yok, ZIP-TASK-02 tetiklenmez)

## Ön koşullar
| Kontrol | Sonuç |
|---|---|
| Python 3.12.8 | ✅ |
| `etsy_api.py whoami` | ✅ HTTP 200 — ZipJewelryDesign, 140 aktif ilan |
| `fx_rate.py` | ✅ USD/TRY 51,417 (ECB/frankfurter, kaynak 2026-12-18) |
| ETSY_LIVE_LOCK | ✅ boş (kilit alınmadı — Etsy yazma gerekmedi) |

## Adım 0 — Yayın tespiti / boyama
- `sheet_scan.py --download` → `urunler_2026-12-20.xlsx`; Sheet son satır 181.
- `sheet_mark_candidates.py` → `to_mark: []`. **Boyanan: yok.**
- API salt okuma (`GET /listings/<id>`), hepsi `state: draft` → **Taslakta bekleyen (boyanmadı):**
  - Pegasus Yüzük (satır 160–161) — 4644344918
  - Poseidon Yüzük (164–165) — 4644346264
  - Şövalye Yemini Yüzük (166–167) — 4644442437
  - Soprano Yüzüğü (180–181) — 4644354421

## Aday tespiti
- Sheet'te boyanmamış 4 ürünün tamamı zaten Etsy taslağında (19–20 Aralık ek koşuları). Taslağı olmayan yeni aday: **YOK**. D-048 dini/Hristiyan öncelikli aday da yok.
- 7b (D-038/D-040): 4 taslağın her birinde ChatGPT AI kapak (`10_AI_MOCKUPS/*_01_HERO_AI_v1.png`) ve `DRAFT_READBACK.json all_ok: true` mevcut → ek TASK-12 işlemi gerekmedi.

## Etsy
- Etsy'ye yazma: yok. Etsy sayfası Chrome'da açılmadı. API: whoami + 4 listing GET (salt okuma). CAPTCHA/429: yok.

## Hatalar
- Yok.
