# ZIP-TASK-01 — Ek üretim 3. parti · 2026-12-13 (zamanlı görev zip-extra-2026-12-13-p3)
Üretim: 16:33 → 17:05 (+03:00) · Durum: DONE (uygun 3 ürünün 3'ü) · Etsy Draft 3 (hepsi geri okumada all_ok) · Publish YOK.

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg n8.1.4 ✅ · `etsy_api.py whoami` HTTP 200 (aktif 59) ✅ · USD/TRY 51,207 (ECB 2026-12-11) ✅ · ETSY_LIVE_LOCK boştu → ZIP-00 aldı (16:33), bırakıldı.
Sheet yeniden indirildi (`sheet_scan.py --download`, salt okuma).

## Aday listesi (Sheet'te boyanmamış)
| Ürün | Satır | Tür | Drive | Sonuç |
|---|---|---|---|---|
| Memento Mori Skull Bileklik | 84–85 | bileklik | 4 foto + video (IMG_3616) | ✅ Draft |
| Pençelerin Gücü Yüzük | 96–97 | yüzük | 3 foto + video | ✅ Draft |
| Akrep Yüzük | 98–99 | yüzük | 3 foto + video | ✅ Draft |
| Maça Ası Oymalı Mühür Yüzük | 100–101 | yüzük | klasör var | ATLANDI — Y (önerilen fiyat) boş |
| Hayatın Kökü Yüzük | 102–103 | yüzük | klasör var | ATLANDI — Y boş |
| Hayat Güzeldir Antik Sikke Kolye | 104–105, 107 | kolye | klasör var | ATLANDI — 925 Y boş, 3 varyant satırı, satır 105/107 ad çakışması (Mısır'ın Sırrı) |
| Mısır'ın Sırrı Yüzük | 106 | yüzük | klasör var | ATLANDI — Y boş, tek varyant satırı |
Mükerrer kontrolü (API, active 59 / draft 0 / inactive 0; başlık+SKU anahtar kelime): eşleşme yok. Kolye işlenmedi (fiyat yok) → Q-53 kopya ID talebi bu partide yok.

## Taslaklar
| Ürün | SKU | Draft ID | Gümüş TL | Mikro altın TL | Görsel | Video | Bölüm | Varyant |
|---|---|---|---|---|---|---|---|---|
| Scorpion Ring | Akrep Yüzük-925/-gold | [4639270801](https://www.etsy.com/your/shops/me/listing-editor/edit/4639270801) | 21.095,24 | 25.822,67 | 14 (13+ambalaj) | ✅ 12 sn | Animal Rings | 90/90 ✅ |
| Claw Ring (Power of the Claws) | Pençelerin Gücü Yüzük-925/-gold | [4639272073](https://www.etsy.com/your/shops/me/listing-editor/edit/4639272073) | 21.095,24 | 25.822,67 | 14 (13+ambalaj) | ✅ 12 sn | Gothic Rings | 90/90 ✅ |
| Memento Mori Bracelet | Memento Mori Skull Bileklik-925/-GOLD | [4639269328](https://www.etsy.com/your/shops/me/listing-editor/edit/4639269328) | 44.732,39 | 57.563,84 | 12 (11+ambalaj) | ✅ 12 sn | Gothic Bracelets | 14/14 ✅ (17–23 cm × 2) |
Fiyat: Sheet Y × 2 × 51,207 (price_match GEÇTİ, H sütunu). Ölçüler yalnız Sheet. listing_validator 8/8 GEÇTİ (yüzükler `--ring`).

## Görseller (V4, D-022/D-023/D-040/D-041)
- 01 HERO = ChatGPT AI_MOCKUP, referansla yan yana + zoom:
  - Akrep: 1/3 KABUL (çöl kumtaşı sahnesi).
  - Pençe: v1 RED (4 tırnak ucu, kapalı halka) → v2 KABUL (3 uç, açık form, web-5 ile birebir).
  - Memento: v1 RED (kafatası dik/önden) · v2 RED (zincir medalyona yandan bağlı) · v3 KABUL (yan yatık kafatası, bağlantı üst/alt). Kilit kutu tipi; gerçek kilidin desenli yüzü sahnede görünmüyor.
- 02 web · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13+ gerçek · 09/11/20 Pillow kartları · son görsel ambalaj (araç ekledi). Açıklamada YZ beyan satırı var.
- Memento: bileklik boy kartı yok (Kara Lale ile aynı neden: SIZE_GUIDES 18–23 cm ↔ D-039 17–23 cm).
- ZIP-TASK-12 Tetik A: yeni rakip kapak çekilmedi; AI tematik kare kapaklar 1. sırada, değişiklik yok.

## Notlar / riskler
- **Memento kafatası rengi:** tüm foto/videoda kafatası altın tonlu, gövde gümüş. Sitede yalnız "925 Ayar Gümüş" yazıyor. 925 varyantında kafatasının kaplamalı mı geldiği doğrulanmadı → açıklamaya "skull appears gold-toned in the photos; message us to confirm" notu kondu. Samet/firma sahibi teyit etmeli.
- Memento ölçü çelişkisi: Sheet genişlik 20 mm / 35 g ↔ site ~10 mm / 40–45 g (ilanda Sheet). Sheet "height 4mm" kullanılmadı.
- Pençe: site EN 14 g ↔ Sheet 12 g (ilanda 12 g). Sheet "width 17 mm" = sitedeki "yükseklik 17 mm".
- Akrep: Sheet'te yalnız ağırlık (12 g) var; genişlik verilmedi.
- Akrep bölümü "Animal Rings" seçildi (Gothic Rings da uygun olabilir). Recipient/Gemstone attribute girilmedi.
- validate_images: 13/14/15_real 1500×2000 (dikey gerçek foto, önceki partilerle aynı; Etsy kabul ediyor).
- CAPTCHA/429 yok. Sheet/Drive'a yazılmadı. Etsy sayfası Chrome'da açılmadı (Chrome yalnız ChatGPT). Görsel yüklemede overwrite gönderilmedi.

Taslakta bekleyen (boyanmadı): Akrep 4639270801, Pençelerin Gücü 4639272073, Memento Mori 4639269328.
QC: ZIP-TASK-02 (production_end 17:05 + 15 dk).
