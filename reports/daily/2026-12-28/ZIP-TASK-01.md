# ZIP-TASK-01 — Daily Product Production · 2026-12-28
- Üretim başlangıç: 06:13 (+03:00) · bitiş: 07:10 · Hedef 3–4 · **Hazırlanan 4 · Etsy Draft 4** (resmi API, D-030; Publish YOK)
- Ön koşullar: Python 3.12.8 ✅ · `etsy_api.py whoami` HTTP 200 ✅ (aktif ilan 203) · ETSY_LIVE_LOCK boştu → alındı/bırakıldı ✅ · Kur USD/TRY 51.604 (ECB/frankfurter, kaynak 2026-12-24, alındı 06:13) ✅ · ffmpeg ✅
- Chrome: yalnız ChatGPT (kapak görselleri). Etsy sayfası açılmadı. Sheet/Drive'a yazma yok.

## Adım 0 — Yayın tespiti (API salt okuma)
- Active doğrulandı → registry `SHEET_MARKED` (Sheet 222–229 zaten sarıydı): Viking Mühür 4649012073 · Joker Mühür 4649015501 · Ejderha Derisi 4649019041 · Ejderha Pulu 4649014522.
- `sheet_mark_candidates.py`: boyanacak satır 0. **Boyanan:** yok (gerek yok). **Taslakta bekleyen (boyanmadı):** bugünkü 4 yeni taslak.

## Aday seçimi
Sheet'te 9 yeni boyanmamış ürün (satır 230–247). D-048 dini öncelik: aday yok (hepsi Yunan mitolojisi/tarih).
- **Arcus Bileklik (230–231)** → kaynak toplandı, ama ürün açık uçlu **kelepçe (cuff)**; bileklik API şablonu Chain & Link + 17–23 cm boy varyantı → uymuyor; varyant yapısı değiştirilemez → **WAITING_DECISION (A-085)**.
- **4 kolye** (Poseidon, Hermes Kanatlı, Medusa Karanlık Güç, Zeus) → API 3 varyasyon yazamıyor → Samet panel kopyası bekler (**A-086**). Hermes Kanatlı Kolye satır 235 SKU çelişkisi + kolyelerde cm sütununda 'mm'.
- Yerine Sheet sırasıyla 4 yüzük alındı.

## Ürünler
| Ürün | SKU | Draft ID | 925 TL | Micro Gold TL | Görsel | Video | SEO | Varyant | Kapak |
|---|---|---|---|---|---|---|---|---|---|
| Herakles Yüzük (240–241) | Herakles Yüzük-925 / -gold | [4649956384](https://www.etsy.com/your/shops/me/listing-editor/edit/4649956384) | 31.126,50 | 39.293,35 | 14 (13 + ambalaj) | ✅ gerçek 12 sn | validator GEÇTİ | 90/90 | AI KABUL 1. deneme |
| Zeus Tanrıların Kralı Yüzük (242–243) | …-925 / -gold | [4649963367](https://www.etsy.com/your/shops/me/listing-editor/edit/4649963367) | 29.765,19 | 36.570,72 | 13 | ✅ gerçek 11 sn | GEÇTİ | 90/90 | AI KABUL 1. deneme |
| Hermes Kanatlı Yüzük (244–245) | …-925 / -gold | [4649958032](https://www.etsy.com/your/shops/me/listing-editor/edit/4649958032) | 31.467,09 | 39.973,49 | 13 | ✅ gerçek 12 sn | GEÇTİ | 90/90 | AI KABUL 1. deneme* |
| Spartan Savaşçı Yüzük (246–247) | …-925 / -gold | [4649958804](https://www.etsy.com/your/shops/me/listing-editor/edit/4649958804) | 22.279,51 | 27.723,73 | 13 | ✅ gerçek 12 sn | GEÇTİ | 90/90 | AI v1 RED → v2 KABUL |

- Fiyat: D-003 (Sheet Y × 2) × D-019 kur; `price_match.py` H sütunu eşleşmesi GEÇTİ (4/4).
- Geri okuma (`DRAFT_READBACK.json`): 4/4 all_ok (state draft, başlık, 13 etiket, bölüm, görsel, video, varyant, fiyat).
- Bölüm: Mythology Rings (Herakles, Zeus, Hermes) · Historical Rings (Spartan).
- Metin: iki tonlu ürünler — gerçek fotoğraflarda gümüş varyant altın aksanlı; Poseidon/Pegasus emsali dil ("micro gold plated accents, as pictured"). Ölçüler yalnız Sheet (genişlik mm, ağırlık).
- *Hermes: ilk gönderimde ChatGPT taslak hafızası Zeus+Hermes promptlarını karıştırdı; durduruldu, temiz sohbette yeniden — deneme sayılmadı.
- 7a D-053 çeviri (10 dil): bkz. "Çeviri durumu" aşağıda.
- 7b TASK-12 Tetik A: API rakip taraması (4 × 12 kapak, `reports/market/COMPETITOR_VISUALS_2026-12-28.md`) → 4 kapak 9/10, dokunulmadı. Not: Hermes aramasında aynı kanatlı Hermes tasarımını satan ≥5 rakip (ZIP-01 bilgisi).

## Çeviri durumu
4/4 ilan 10/10 dil (nl, fr, de, it, ja, pl, pt, ru, es, sv) — `listing_translate.py push`, hata yok, 429 yok. Toplam 40 dil yazımı.

## Hatalar / riskler
- Spartan v1 kapak yanlış ürün (RED) → v2 KABUL. Kapak yerleştirme betiği ilk koşuda bilgi kartlarını sıradan düşürdü; taslaktan önce düzeltildi.
- Hermes yüzük için pazarda aynı tasarım yaygın → fiyat rekabeti riski (bilgi).
- QC başlangıcı: zip-task-02-qc, production_end + ≥15 dk.
- QC başlangıç: ≥ production_end + 15 dk (zip-task-02-qc, 30 dk'lık tetik).
