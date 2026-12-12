# ZIP-TASK-01 — Ek üretim 2. parti · 2026-12-13 (zamanlı görev zip-extra-2026-12-13-0000)
Üretim: 2026-12-12 23:07 → 23:50 (+03:00; zamanlayıcı görevi 00:00'dan önce başlattı) · Durum: PARTIAL (hedef 4, uygun ürün 3) · Etsy Draft 3 (hepsi geri okumada all_ok) · Publish YOK.

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg n8.1.4 ✅ · `etsy_api.py whoami` HTTP 200 (aktif 56) ✅ · USD/TRY 51,207 (ECB 2026-12-11) ✅ · ETSY_LIVE_LOCK boş → ZIP-00 aldı (23:08), bırakıldı.
1. parti DONE durumdaydı (yarım iş yok). Sheet tarandı (xlsx, salt okuma): satır 95'ten sonra yeni ürün yok.

## Aday listesi (Sheet'te boyanmamış, 1. partide işlenmemiş)
| Ürün | Tür | Drive | Sonuç |
|---|---|---|---|
| Ejderha Taşlı Yüzük | yüzük | 3 foto + video | ✅ Draft |
| Antik Roma Yüzüğü | yüzük | 3 foto + video | ✅ Draft |
| Kara Lale Bileklik | bileklik | 2 foto + video | ✅ Draft (D-039 şablonu) |
| Memento Mori Skull Bileklik | bileklik | 4 foto, **video yok** | ATLANDI — D-023/ZIP-TASK-01: bileklikte video yoksa atla |
4. ürün yok: kalan tek aday videosuz; sahte/eksik ürün oluşturulmadı. Kolye adayı yok.
Mükerrer kontrolü: `etsy_draft.py` API (Active+Draft başlık/SKU) — eşleşme yok.

## Taslaklar
| Ürün | SKU | Draft ID | Gümüş TL | Mikro altın TL | Görsel | Video | SEO / bölüm | Varyant |
|---|---|---|---|---|---|---|---|---|
| Twin Dragon Ring with Red Stone | Ejderha Taşlı Yüzük-925/-gold | [4638824864](https://www.etsy.com/your/shops/me/listing-editor/edit/4638824864) | 27.849,44 | 35.615,49 | 12 | ✅ 12 sn | ✅ Gothic Rings | 90/90 ✅ |
| Ancient Roman Ring | Antik Roma Yüzüğü-925/-gold | [4638829561](https://www.etsy.com/your/shops/me/listing-editor/edit/4638829561) | 19.069,49 | 22.446,08 | 13 | ✅ 12 sn | ✅ Historical Rings | 90/90 ✅ |
| Fleur de Lis Bracelet (Black Tulip) | Kara Lale Bileklik-925/-gold | [4638826070](https://www.etsy.com/your/shops/me/listing-editor/edit/4638826070) | 25.147,76 | 31.226,03 | 7 | ✅ 9 sn | ✅ bölümsüz (D-039) | 14/14 ✅ (17–23 cm × 2 materyal) |
Fiyat: Sheet Y × 2 × 51,207 (price_match GEÇTİ, H sütunu). Ölçüler yalnız Sheet (genişlik, ağırlık). listing_validator: 8/8 GEÇTİ (yüzükler `--ring`).

## Görseller (V4, D-022/D-023/D-040)
- 01 HERO = ChatGPT AI_MOCKUP, üçü de 1. denemede KABUL (referansla yan yana; Antik Roma'da figür dizilimi web-4 ile birebir, Kara Lale'de istakoz kilit gerçek üründe var). Yüzük kapaklarında yalnız global doygunluk %80 (sıcak ışık gümüşü altın gibi göstermesin).
- 02 web · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13–14 gerçek · 09/11/20 Pillow kartları. Açıklamada YZ beyan satırı var.
- Kara Lale: bileklik boy kartı ÜRETİLMEDİ — `brand/SIZE_GUIDES.json` 18–23 cm + "+1 cm" diyor, D-039 varyantı 17–23 cm; çelişki çözülene kadar kart yok (açıklamada BRACELET LENGTH bölümü var).
- ZIP-TASK-12 Tetik A: yeni rakip kapak çekilmedi; p1 bulgusu (rakip kapaklar çoğunlukla beyaz/gri zemin, küçük ürün) geçerli sayıldı → AI tematik kare kapaklar 1. sırada, değişiklik yok.

## Adım 0 — yayın tespiti (API salt okuma)
Active doğrulandı → registry `PUBLISHED_VERIFIED`: Vitruvius Kolye 4638328062, Mühür Kolye 4638325368, Kırık Taş 4638565176, Rüzgar ve Çiçekler 4638568729, Kaşifin Mührü 4638569443, Japon Lotus 4638567262.
**Boyanan: yok** — bu zamanlı görevde Sheets'e yazma yasak. Bu 6 ürünün Sheet satırları (76–83, 86–87, 90–91) 06:00 ZIP-TASK-01 Adım 0'da boyanmalı.
Taslakta bekleyen (boyanmadı): Ejderha Taşlı 4638824864, Antik Roma 4638829561, Kara Lale 4638826070.

## Notlar / riskler
- Kara Lale iade metni kolye uyarlamasıyla aynı mantıkta bileklik için uyarlandı ("bracelet length") — Q-28a (Samet onayı) hâlâ açık.
- Ejderha taşı açıklamada "red cubic zirconia (CZ)" (D-025), başlıkta yalnız "Red Stone". Gemstone attribute'u girilmedi.
- Kara Lale "height 4mm" (Sheet cm sütununda mm) ilanda kullanılmadı; yalnız genişlik 9,5 mm ve 16 g.
- Kara Lale halka motifi tanınmış bir marka stilinde haç motifine benziyor; ilanda marka adı yok.
- CAPTCHA/429 yok. Sheet/Drive'a yazılmadı. Etsy sayfası Chrome'da açılmadı (Chrome yalnız ChatGPT).

QC: ZIP-TASK-02 07:00'den itibaren (production_end + 15 dk).
