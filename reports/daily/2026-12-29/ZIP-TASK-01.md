# ZIP-TASK-01 — Daily Product Production · 2026-12-29
- Üretim başlangıç: 06:13 (+03:00) · bitiş: 07:17 · Hedef 3–4 + D-057 tek gün eki (4 kolye kopyası + Arcus kelepçe)
- **Hazırlanan 5 · Etsy taslağı 5** (1 yeni API taslağı + 4 panel kopyası API ile dolduruldu; Publish YOK, D-021)
- Ön koşullar: Python 3.12.8 ✅ · ffmpeg ✅ · `etsy_api.py whoami` HTTP 200 ✅ (aktif ilan 210) · ETSY_LIVE_LOCK boştu → alındı/bırakıldı ✅ · Kur USD/TRY 51.648 (ECB/frankfurter, kaynak 2026-12-28, alındı 06:12) ✅
- Chrome: yalnız ChatGPT (5 kapak, her biri ayrı sekme). Etsy sayfası açılmadı. Drive'a yazma yok. Sheet'e yalnız D-020 sarı boyama.

## Adım 0 — Yayın tespiti + boyama
- API: Herakles 4649956384, Zeus Tanrıların Kralı 4649963367, Hermes Kanatlı Yüzük 4649958032, Spartan Savaşçı 4649958804 → **active** (Samet yayınladı).
- `sheet_mark_candidates.py` → 8 satır. C sütunu SKU'ları doğrulandı → **Boyanan: Sheet 240–247** (yalnız arka plan, A–Z), yeniden okundu: 240–247 sarı, 239 beyaz ✅ → registry `SHEET_MARKED`.
- **Taslakta bekleyen (boyanmadı):** bugünkü 5 taslak (Arcus 230–231, Poseidon 232–233, Hermes 234–235, Medusa 236–237, Zeus 238–239).

## Aday seçimi
Sheet'te boyanmamış ürün yalnız D-057 kapsamındaki 5 ürün; normal 3–4 hedefi için ek aday yok (Sheet son satır 247). D-048 dini öncelik: aday yok.

## Ürünler
| Ürün (Sheet) | SKU (Sheet) | Taslak ID | 925 TL | Micro Gold TL | Görsel | Video | SEO | Varyant | Kapak |
|---|---|---|---|---|---|---|---|---|---|
| Arcus Bileklik (230–231) | Arcus Bileklik-925 / -gold | [4650747607](https://www.etsy.com/your/shops/me/listing-editor/edit/4650747607) | 48.522,26 ✅ yazıldı | 62.826,69 ✅ | 14 (13 + ambalaj) | ✅ gerçek 12 sn | validator GEÇTİ | 6/6 (S/M/L × materyal) ✅ | AI KABUL 1. deneme |
| Poseidon Kolyesi (232–233) | Poseidon Kolyesi-925 / -gold | [4650435334](https://www.etsy.com/your/shops/me/listing-editor/edit/4650435334) | 21.276,91 ⚠ panel | 26.384,90 ⚠ panel | 12 (11 + ambalaj) | ✅ gerçek 9 sn | GEÇTİ | 20/20 yapı ✅, fiyat ✗ | AI KABUL 1. deneme |
| Hermes Kanatlı Kolye (234–235) | -925 / **satır 235 hatalı** | [4650441375](https://www.etsy.com/your/shops/me/listing-editor/edit/4650441375) | 22.979,23 ⚠ panel | 28.768,97 ⚠ panel | 11 (10 + ambalaj) | ✅ gerçek 7 sn | GEÇTİ | 20/20 yapı ✅, fiyat ✗ | AI KABUL 1. deneme |
| Medusa Karanlık Güç Kolyesi (236–237) | …-925 / -gold | [4650441259](https://www.etsy.com/your/shops/me/listing-editor/edit/4650441259) | 21.616,75 ⚠ panel | 27.066,65 ⚠ panel | 12 (11 + ambalaj) | ✅ gerçek 11 sn | GEÇTİ | 20/20 yapı ✅, fiyat ✗ | AI KABUL 1. deneme |
| Zeus Kolyesi (238–239) | Zeus Kolyesi-925 / -gold | [4650441097](https://www.etsy.com/your/shops/me/listing-editor/edit/4650441097) | 20.254,28 ⚠ panel | 24.341,70 ⚠ panel | 12 (11 + ambalaj) | ✅ gerçek 10 sn | GEÇTİ | 20/20 yapı ✅, fiyat ✗ | AI KABUL 1. deneme |

- Fiyat: D-003 (Sheet Y × 2) × D-019 kur; `price_match.py` H sütunu eşleşmesi 5/5 GEÇTİ (Hermes: SKU uyarısı, aşağıda).
- Kopya eşleşmesi D-057 sırasıyla atandı: 4650435334 → Poseidon, 4650441375 → Hermes, 4650441259 → Medusa, 4650441097 → Zeus (ilk API okumasında dördü de "Double Axe" başlıklı draft'tı).
- Geri okuma (`DRAFT_READBACK.json`): Arcus all_ok ✅. Kolyeler: state draft, başlık, 13 etiket, bölüm (Mythology Necklaces), görseller, video, varyant yapısı ✅ — **yalnız fiyat ✗** (Q-53: API 3 varyasyonlu envantere yazamıyor, HTTP 409).
- Bölüm: kolyeler Mythology Necklaces · Arcus Gothic Bracelets (bileklik bölümü 2026-12-12'den beri var; diğer 5 bileklik de orada).
- Ölçüler yalnız Sheet: kolye yüksekliği cm sütununda mm yazılı → 28/38/33/30 mm olarak kullanıldı; Arcus genişlik 12.5 mm, 45 g; boylar D-057.

### Panelde girilecek fiyat / SKU tablosu (A-092)
| Taslak | Ürün | 925 Sterling Silver (TL) | Micro Gold Plated (TL) | SKU 925 | SKU gold |
|---|---|---|---|---|---|
| 4650435334 | Poseidon | 21.276,91 | 26.384,90 | Poseidon Kolyesi-925 | Poseidon Kolyesi-gold |
| 4650441375 | Hermes Kanatlı | 22.979,23 | 28.768,97 | Hermes Kanatlı Kolye-925 | **Sheet 235 hatalı ('-925' yazıyor ama varyant Mikro Altın) — firma sahibi düzeltmeli; varyanta göre tahmin YAZILMADI** |
| 4650441259 | Medusa | 21.616,75 | 27.066,65 | Medusa Karanlık Güç Kolyesi-925 | Medusa Karanlık Güç Kolyesi-gold |
| 4650441097 | Zeus | 20.254,28 | 24.341,70 | Zeus Kolyesi-925 | Zeus Kolyesi-gold |
Fiyat her zincir tipi ve boy için aynı (yalnız materyale göre). **Dikkat:** kopyalarda SKU hâlâ "Keskin Balta Kolye" (canlı Double Axe ile aynı) — yayından önce değiştirilmeli.

## Görsel kalite kapısı (D-022/D-040/D-041)
- 5 kapak ChatGPT (Zip Silver, ayrı sekmeler), 2 web render + 1 gerçek foto referans, STRICT PRODUCT FIDELITY; referansla yan yana kontrol → 5/5 KABUL ilk denemede. Son görsel ambalaj (etsy_draft.py otomatik).
- **Poseidon:** site render'ı tacı ALTIN gösteriyor, gerçek 925 gümüş üründe taç gümüş → kapak gümüş taçla üretildi; altın taçlı render (04) setten çıkarıldı (yanıltıcı olmasın), metinde altın iddiası yok.
- **Medusa:** render'daki çene altı ton gölge/yansıma (altın bant değil); kapakta altın yok.
- **Arcus:** gerçek fotoda haçların arasında fleur-de-lis motifi görüldü → açıklama buna göre düzeltildi.
- Her sette ≥3 düzenlenmemiş gerçek foto (03 + 13+), gerçek Drive videosu.
- Arcus için yeni kart: `info_card.py cuff_size` (S/M/L cm + inç; "+1 cm" kuralı kelepçeye uygulanmadı).

## 7b — TASK-12 Tetik A
API rakip taraması (5 × 12 kapak, `reports/market/COMPETITOR_VISUALS_2026-12-29.md`) → 5 kapak 9/10, dokunulmadı. Rakiplerin çoğu madalyon/düz stüdyo; Medusa ve Zeus'ta benzer 3B baş kolye satan rakipler var (ZIP-01 bilgisi).

## 7a — Çeviri durumu (D-053)
5/5 ilan 10/10 dil (nl, fr, de, it, ja, pl, pt, ru, es, sv) — `listing_translate.py push`, hata yok, 429 yok; toplam 50 dil yazımı. Kolye kopyalarındaki eski Double Axe çevirileri üzerine yazıldı (PUT). Materyal: mikro altın her dilde kaplama olarak.

## Hatalar / riskler
- Kolye fiyat/SKU panelde girilmeden yayınlanmamalı (fiyat şu an Double Axe kopyasından kalma).
- Hermes Kanatlı Kolye Sheet satır 235 SKU hatası (firma sahibi).
- İndirilenler'de aynı adlı eski dosya nedeniyle ilk taşıma yanlış dosyayı aldı; fark edildi ve geri alındı, etkisi yok (ERROR_LOG).
- `cuff_properties.json` eksikti → türetildi (id'ler taksonomi 1198 ile doğrulandı).
- Bitiş boyama kontrolü: yeni boyanacak satır yok.
- QC başlangıcı: zip-task-02-qc, production_end + ≥15 dk.
