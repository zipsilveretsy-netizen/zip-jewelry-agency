# ZIP-TASK-01 — Daily Product Production · 2027-01-01
- Üretim başlangıç: 06:13 (+03:00) · bitiş: 06:41 · Hedef 3–4 · **Hazırlanan 2 · Etsy Draft 2** (resmi API, D-030; Publish YOK)
- Hedefin altında kalma nedeni: Sheet'te boyanmamış yalnız 3 ürün vardı (Oğlak zaten taslakta, Kıpçak, Ejderhanın Öfkesi). Sahte/telafi ürün yok. **Sheet son satır 259 — yarın için yeni aday YOK** (firma sahibi yeni ürün eklemedikçe).
- Ön koşullar: Python 3.12.8 ✅ · `etsy_api.py whoami` HTTP 200 ✅ (aktif ilan 219) · ETSY_LIVE_LOCK boştu → alındı/bırakıldı ✅ · Kur USD/TRY 51.838 (ECB/frankfurter, kaynak 2026-12-31, alındı 06:13) ✅ · ffmpeg ✅
- Chrome: yalnız ChatGPT (kapak görselleri, 2 sekme; kapatıldı). Etsy sayfası açılmadı. Drive'a yazma yok. Sheet'e yalnız D-020 sarı boyama.

## Adım 0 — Yayın tespiti + boyama
- API: 4652315952 (Başmelekler), 4652316416 (Aslan), 4652322073 (Yay) → **active** (Samet elle yayınladı) → PUBLISHED_VERIFIED → SHEET_MARKED.
- **Boyanan:** satır 248–249 (Aslan Burcu Mührü), 250–251 (Yay Burcu Mührü), 258–259 (Başmelekler Koruyucu) — C sütunu SKU doğrulandı, yalnız arka plan rengi A–Z, yeniden indirilerek doğrulandı; `sheet_mark_candidates.py` sonda 0.
- **Taslakta bekleyen (boyanmadı):** Oğlak Burcu Mührü 4652322545 (252–253) · bugünkü Kıpçak 4652973333 (254–255) · Ejderhanın Öfkesi 4652973789 (256–257).

## Aday seçimi
D-048: dini temalı aday yok → Sheet sırası: Kıpçak Yüzük (254–255), Ejderhanın Öfkesi Yüzük (256–257). Mükerrer: registry'de yok; `etsy_draft.py` API Active+Draft kontrolünden geçti.

## Ürünler
| Ürün | SKU | Draft ID | 925 TL | Micro Gold TL | Görsel | Video | SEO | Varyant | Kapak |
|---|---|---|---|---|---|---|---|---|---|
| Kıpçak Yüzük (254–255) → "Kipchak Warrior Ring" | Kıpçak Yüzük-925 / -gold | [4652973333](https://www.etsy.com/your/shops/me/listing-editor/edit/4652973333) | 22.379,50 | 28.190,54 | 16 (15 + ambalaj) | ✅ gerçek 12 sn | validator GEÇTİ | 90/90 | AI KABUL 1. deneme |
| Ejderhanın Öfkesi Yüzük (256–257) → "Dragon's Fury Ring" | Ejderhanın Öfkesi Yüzük-925 / -gold | [4652973789](https://www.etsy.com/your/shops/me/listing-editor/edit/4652973789) | 20.670,92 | 25.456,61 | 15 (14 + ambalaj) | ✅ gerçek 8,5 sn | validator GEÇTİ | 90/90 | AI KABUL 1. deneme |

- Fiyat: D-003 (Sheet Y × 2) × D-019 kur; `price_match.py` H sütunu eşleşmesi GEÇTİ (2/2).
- Geri okuma (`DRAFT_READBACK.json`): 2/2 all_ok (state draft, başlık, 13 etiket, bölüm, görsel, video, varyant, fiyat).
- Bölüm: Historical Rings (Kıpçak) · Mythology Rings (Ejderha).
- Görsel seti: 01 ChatGPT kapak (D-040; 2 web + 1 gerçek foto referansı, referansla yan yana kontrol) · 02/04–08 web · 03 düzenlenmemiş gerçek foto · 13+ gerçek Drive fotoğrafları · 09 detay / 11 yüzük ölçü / 20 sipariş-bakım kartları · son görsel ambalaj (D-041).
- Ölçüler yalnız Sheet'ten: Kıpçak genişlik 25 mm, ~14 g; Ejderha genişlik 10 mm, ~11 g. **Sitede farklı:** Kıpçak 11 g, Ejderha ~13,5 g → kullanılmadı (LISTING_PROMPT §2).
- Ejderha sitesinde 2 görsel dosya adı "gemini-generated-image…" (olası AI) → sete alınmadı (`01_WEBSITE_IMAGES/_excluded_possibly_ai/`).
- 7b TASK-12 Tetik A: API rakip taraması (2 × 10 kapak, `reports/market/COMPETITOR_VISUALS_2027-01-01.md`) → 2 kapak 9/10, dokunulmadı.

## Çeviri durumu (D-053)
2/2 ilan 10/10 dil (nl, fr, de, it, ja, pl, pt, ru, es, sv) — dry-run hatasız, 429 yok. Materyal: her dilde mikro kaplama ifadesi (gerçek altın iddiası yok).

## Hatalar / riskler
- `validate_images.py` web görsellerinde (2048 px) boyut FAIL veriyor — dünkü kabul edilmiş setlerle aynı durum (kare, Etsy yüklemesi sorunsuz); 05_web Kıpçak 1,19 MB uyarısı, yükleme başarılı.
- `place_hero.py`: Ejderha'da 04–08 dolu olduğundan web 01 görseli düştü (bilinen davranış, backlog'da).
- Registry'ye ürün girişi elle yapıldı (ZJ-125/126); TASK_QUEUE'ya görev yazılmadı (dünkü koşu ile aynı uygulama).
- Rakip fiyatlar (~$55–$215) liste fiyatımızın altında — bilgi (ZIP-07/11).
- QC başlangıcı: zip-task-02-qc, production_end (06:41) + ≥15 dk.
