# ZIP-TASK-01 — Daily Product Production · 2026-12-31
- Üretim başlangıç: 06:13 (+03:00) · bitiş: 07:02 · Hedef 3–4 · **Hazırlanan 4 · Etsy Draft 4** (resmi API, D-030; Publish YOK)
- Ön koşullar: Python 3.12.8 ✅ · `etsy_api.py whoami` HTTP 200 ✅ (aktif ilan 215) · ETSY_LIVE_LOCK boştu → alındı/bırakıldı ✅ · Kur USD/TRY 51.702 (ECB/frankfurter, kaynak 2026-12-30, alındı 06:13) ✅ · ffmpeg ✅
- Chrome: yalnız ChatGPT (kapak görselleri). Etsy sayfası açılmadı. Sheet/Drive'a yazma yok.

## Adım 0 — Yayın tespiti + boyama
- Registry'de bekleyen taslak yoktu (dünkü 5 ilan zaten SHEET_MARKED). `sheet_mark_candidates.py` (başta ve sonda): boyanacak satır 0.
- **Boyanan:** yok. **Taslakta bekleyen (boyanmadı):** bugünkü 4 taslak (Sheet 248–253, 258–259).

## Aday seçimi
Sheet'e 6 yeni ürün eklenmiş (satır 248–259). **D-048 dini öncelik:** Başmelekler Koruyucu Yüzük (258–259) önce alındı; sonra Sheet sırasıyla Aslan (248–249), Yay (250–251), Oğlak (252–253) Burcu Mührü yüzükleri. Kalan 2 ürün yarına: **Kıpçak Yüzük (254–255)**, **Ejderhanın Öfkesi Yüzük (256–257)**.
Mükerrer: registry'de yok; `etsy_draft.py` API Active+Draft kontrolünden geçti.

## Ürünler
| Ürün | SKU | Draft ID | 925 TL | Micro Gold TL | Görsel | Video | SEO | Varyant | Kapak |
|---|---|---|---|---|---|---|---|---|---|
| Başmelekler Koruyucu Yüzük (258–259) | Başmelekler Koruyucu Yüzük-925 / -gold | [4652315952](https://www.etsy.com/your/shops/me/listing-editor/edit/4652315952) | 20.275,46 | 24.367,15 | 17 (16 + ambalaj) | ✅ gerçek 12 sn | validator GEÇTİ | 90/90 | AI KABUL 1. deneme |
| Aslan Burcu Mührü Yüzük (248–249) | Aslan Burcu Mührü Yüzük-925 / -gold | [4652316416](https://www.etsy.com/your/shops/me/listing-editor/edit/4652316416) | 21.639,36 | 27.093,92 | 15 | ✅ gerçek 12 sn | GEÇTİ | 90/90 | AI KABUL 1. deneme |
| Yay Burcu Mührü Yüzük (250–251) | Yay Burcu Mührü Yüzük-925 / -gold | [4652322073](https://www.etsy.com/your/shops/me/listing-editor/edit/4652322073) | 21.639,36 | 27.093,92 | 16 | ✅ gerçek 12 sn | GEÇTİ | 90/90 | AI KABUL 1. deneme |
| Oğlak Burcu Mührü Yüzük (252–253) | Oğlak Burcu Mührü Yüzük-925 / -gold | [4652322545](https://www.etsy.com/your/shops/me/listing-editor/edit/4652322545) | 21.639,36 | 27.093,92 | 15 | ✅ gerçek 12 sn | GEÇTİ | 90/90 | AI KABUL 1. deneme |

- Fiyat: D-003 (Sheet Y × 2) × D-019 kur; `price_match.py` H sütunu eşleşmesi GEÇTİ (4/4).
- Geri okuma (`DRAFT_READBACK.json`): 4/4 all_ok (state draft, başlık, 13 etiket, bölüm, görsel, video, varyant, fiyat).
- Bölüm: Religious Rings (Başmelekler) · Symbolic Rings (3 burç yüzüğü).
- Görsel seti: 01 ChatGPT kapak (D-040; 2 web + 1 gerçek foto referansı, referansla yan yana kontrol) · 02/04–08 web · 03 düzenlenmemiş gerçek foto · 13+ gerçek Drive fotoğrafları · 09 detay / 11 yüzük ölçü / 20 sipariş-bakım kartları · son görsel ambalaj (D-041).
- Ölçüler yalnız Sheet'ten: Başmelekler genişlik 10 mm, ~10 g; burç yüzükleri genişlik 20 mm, ~13 g. **Sitede farklı:** Başmelekler ~11 g, burçlar ~18 g → kullanılmadı (LISTING_PROMPT §2). Başmelekler site metni "yuvarlak yüzey" diyor, ürün geniş bant — metin gerçek fotoğrafa göre yazıldı.
- 7b TASK-12 Tetik A: API rakip taraması (4 × 10 kapak, `reports/market/COMPETITOR_VISUALS_2026-12-31.md`) → 4 kapak 9/10, dokunulmadı.

## Çeviri durumu (D-053)
4/4 ilan 10/10 dil (nl, fr, de, it, ja, pl, pt, ru, es, sv) — `listing_translate.py push`, dry-run hatasız, 429 yok. Toplam 40 dil yazımı; ürüne özgü 4 paragraf/dil TM'ye eklendi. Materyal: her dilde mikro kaplama ifadesi (gerçek altın iddiası yok).

## Hatalar / riskler
- `place_hero.py`: Başmelekler ve Oğlak'ta 04–08 dolu olduğundan eski web 01 görseli taşınamadı, AI kapakla değişti (her üründe yeterli web görseli var; backlog'a yazıldı).
- Burç kategorisinde rakip fiyatlar ($14–$270) bizim liste fiyatımızın belirgin altında — bilgi (ZIP-07/11).
- QC başlangıcı: zip-task-02-qc, production_end + ≥15 dk.
- QC başlangıç: ≥ 07:02 + 15 dk (zip-task-02-qc, 30 dk'lık tetik).
