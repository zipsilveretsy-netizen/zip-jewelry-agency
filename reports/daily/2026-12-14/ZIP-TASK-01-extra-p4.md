# ZIP-TASK-01 — Ek üretim 4. parti · 2026-12-14 (zamanlı görev zip-extra-2026-12-14-p4)
Üretim: 17:40 → 18:40 (+03:00) · Durum: DONE · Etsy Draft 9 (hepsi geri okumada all_ok) · Kolye yerel paket 3 (Etsy'ye eklenmedi, Q-53) · Publish YOK.

## Ön koşullar
Python 3.12.8 ✅ · ffmpeg n8.1.4 ✅ · `etsy_api.py whoami` HTTP 200 (aktif 64) ✅ · USD/TRY 51,207 (ECB 2026-12-11, alındı 17:40) ✅ · ETSY_LIVE_LOCK boştu → ZIP-00 aldı, bırakıldı.
Sheet yeniden indirildi (`sheet_scan.py --download`, salt okuma); Y değerleri koordinatör ön taramasıyla birebir aynı (H sütunu eşleşmesi kontrol edildi).
Mükerrer kontrolü (API; active 64 / draft 0 / inactive 0; başlık+SKU+anahtar kelime): eşleşme yok. Drive: 12 klasörün hepsinde gerçek foto + video var.

## Etsy Draft (yüzük + bileklik)
| Ürün | SKU | Draft ID | Gümüş TL | Mikro altın TL | Görsel | Video | Bölüm |
|---|---|---|---|---|---|---|---|
| Ace of Spades Ring (Maça Ası) | Maça Ası Oymalı Mühür Yüzük-925/-gold | [4640080319](https://www.etsy.com/your/shops/me/listing-editor/edit/4640080319) | 21.095,24 | 25.822,67 | 14 | ✅ 12 sn | Gothic Rings |
| Root of Life Ring (Hayatın Kökü) | Hayatın Kökü Yüzük-925/-gold | [4640082275](https://www.etsy.com/your/shops/me/listing-editor/edit/4640082275) | 19.745,42 | 23.796,92 | 13 | ✅ 11,6 sn | Symbolic Rings |
| Egyptian Hieroglyph Ring (Mısır'ın Sırrı) | Mısır’ın Sırrı Yüzük-925/-gold | [4640077400](https://www.etsy.com/your/shops/me/listing-editor/edit/4640077400) | 19.069,49 | 22.446,08 | 13 | ✅ 10,3 sn | Historical Rings |
| Roman Legion Skull Ring | Roma Lejyonu Kafatası Yüzüğü-925/-gold | [4640079440](https://www.etsy.com/your/shops/me/listing-editor/edit/4640079440) | 21.095,24 | 25.822,67 | 11 | ✅ 12 sn | Historical Rings |
| Laurel Wreath Skull Ring (Defne Çelengi) | Defne Çelengi Kafatası Yüzüğü-925/-gold | [4640088143](https://www.etsy.com/your/shops/me/listing-editor/edit/4640088143) | 21.095,24 | 25.822,67 | 14 | ✅ 12 sn | Gothic Rings |
| Last Supper Signet Ring (Son Akşam Yemeği II) | Son Akşam Yemeği Yüzüğü lI-925/-gold | [4640090367](https://www.etsy.com/your/shops/me/listing-editor/edit/4640090367) | 21.771,17 | 27.511,47 | 14 | ✅ 12 sn | Religious Rings |
| Stormflower Ring (Fırtına Çiçeği) | Fırtına Çiçeği Yüzük-925/-gold | [4640085456](https://www.etsy.com/your/shops/me/listing-editor/edit/4640085456) | 19.745,42 | 23.796,92 | 15 | ✅ 12 sn | Statement Rings |
| Wings of Rebellion Ring (İsyanın Kanatları) | İsyanın Kanatları Yüzüğü-925/-gold | [4640094377](https://www.etsy.com/your/shops/me/listing-editor/edit/4640094377) | 21.771,17 | 27.511,47 | 14 | ✅ 12 sn | Gothic Rings |
| Guild Bracelet (Lonca) | Lonca Bileklik-925/-gold | [4640096319](https://www.etsy.com/your/shops/me/listing-editor/edit/4640096319) | 34.602,62 | 44.732,39 | 13 | ✅ 11,8 sn | Gothic Bracelets |
Fiyat: Sheet Y × 2 × 51,207 (price_match GEÇTİ). Yüzük varyant 90/90, bileklik 14/14 (17–23 cm × 2, D-044). Görsel sayısı ambalaj (son) dahil. listing_validator 12/12 GEÇTİ.

## Kolyeler — yerel paket TAM, Etsy'ye eklenmedi (Q-53)
| Ürün | Gümüş TL | Mikro altın TL | Görsel | Video | dry-run |
|---|---|---|---|---|---|
| Life is Beautiful Coin Necklace (Hayat Güzeldir) | 20.758,29 | 25.147,76 | 13+ambalaj | ✅ 8,5 sn | HATA yok |
| Spartan Warrior Necklace | 20.758,29 | 25.147,76 | 10+ambalaj | ✅ 12 sn | HATA yok |
| Armored Skull Necklace (Kuru Kafa Zırhlı) | 19.745,42 | 23.796,92 | 10+ambalaj | ✅ 9,5 sn | HATA yok |
**Samet'ten 3 kolye kopya ID'si bekleniyor** → `etsy_draft.py --into <ID> <slug>`.

## Görseller (V4, D-022/D-023/D-040/D-041)
- 12 üründe 01 HERO = ChatGPT AI_MOCKUP (koleksiyon sahnesi), referansla yan yana kontrol: 12/12 ilk denemede KABUL. Yazılar zoom ile kontrol: "SPQR", "LAST SUPPER"/"PRAY FOR US", Yunanca yazı (referansla aynı stil).
- 02 web stüdyo · 03 düzenlenmemiş gerçek Drive fotoğrafı · 04–08 web · 13+ gerçek · 09/11/12/20 Pillow kartları · Lonca: 21 bileklik boy kartı (17–23 cm) ambalajdan hemen önce · son görsel ambalaj (araç ekledi). Açıklamalarda YZ beyan satırı var.
- ZIP-TASK-12 Tetik A: AI tematik kare kapaklar 1. sırada, değişiklik yok.

## Sheet / veri hataları (Sheet'e yazılmadı)
- **Sheet satır 107 link hatası:** A hücresi Hayat Güzeldir kolye linki; ad/SKU/ölçü Mısır'ın Sırrı gold → Mısır'ın Sırrı gold varyantı sayıldı (Y 219,17).
- Fırtına Çiçeği genişlik "14m": site genişlik vermiyor → doğrulanamadı, ilanda genişlik YOK (yalnız 9 g).
- Son Akşam Yemeği II SKU'su Sheet'te "lI" (küçük L + büyük I) yazılmış; olduğu gibi kullanıldı.
- Kolyelerde Yükseklik sütunu cm tanımlı ama "mm" yazılmış (27/28/39 mm) → mm olarak kullanıldı.
- Site ↔ Sheet çelişkileri (ilanda Sheet): Maça Ası site ~21 g ↔ Sheet 12 g · Defne site ~20 g/25 mm ↔ Sheet 12 g/21 mm · Son Akşam II site ~17 g ↔ 13 g · İsyan site ~12 g ↔ 13 g · Mısır site ~8–9 g ↔ 7 g · Hayat Güzeldir site sikke 22 mm ↔ Sheet 25×27 mm · Spartan site ~12 g ↔ 11 g · Kuru Kafa site ~12 g ↔ 9 g.

## Notlar / riskler
- Son Akşam Yemeği II: mevcut Last Supper ilanları (4612278322, 4630639250) geniş bant; yeni ürün dikdörtgen mühür + omuzlarda "PRAY FOR US"/"LAST SUPPER" → FARKLI tasarım, başlık "Last Supper Signet Ring … Pray For Us" ve açıklamada fark belirtildi.
- Hayatın Kökü ↔ mevcut Tree of Life Signet (4628927568): farklı site ürünü (bant ↔ mühür), mükerrer değil.
- Fırtına Çiçeği mavi taşı ve Kuru Kafa kulpundaki kırmızı taşlar: taş türü kaynakta yok → "stone type not specified", Gemstone attribute boş.
- Hayat Güzeldir: site "24 ayar altın kaplama" diyor; ilanda yalnız "Micro Gold Plated" (kural). Stüdyo fotoğrafları altın tonlu.
- Recipient attribute girilmedi. CAPTCHA/429 yok (API log 429 = 0). Sheet/Drive'a yazılmadı. Etsy sayfası Chrome'da açılmadı (yalnız ChatGPT). Görsel yüklemede overwrite gönderilmedi.

Taslakta bekleyen (boyanmadı): 9 taslak yukarıda. QC: ZIP-TASK-02 (production_end 18:40 + 15 dk).

## Ek (koordinatör notu, Samet cevapları — ~18:50–19:10)
- Mısır'ın Sırrı: link satır 106'dan (misirin-sirri-yuzuk) — kayıtta zaten bu link vardı; satır 107 = gold onaylandı.
- Fırtına Çiçeği: Samet 14 mm doğruladı → açıklamaya "Width: 14 mm", 09 detay kartı yenilendi, taslak 4640085456 yeniden dolduruldu. `--into` önce yükleyip sonra sildiği için 20 görsel limitine takıldı; eski 15 görsel silinip eksik 10 sırayla yüklendi → geri okuma all_ok, 15 görsel, 1. AI kapak, son ambalaj.
- Kolye kopyaları `--into` ile dolduruldu (state=draft; başlık/açıklama/tag/bölüm/görsel/video doğru, Vitruvius içeriği kalmadı). Açıklamadaki iade bölümü yayındaki Vitruvius kolye metninden alındı. Hayat Güzeldir'de 7+14 > 20 olacağı için önce 1 eski görsel silindi.
- **Fiyat + SKU API ile yazılamadı (409, 3 varyasyon)** → Samet panelden girecek. Kopyalarda şu an kaynak ilandan kalan fiyat 21.050,33 / 25.767,70 TL ve SKU "Örtülü Vestal Kolye" var — YAYINDAN ÖNCE DEĞİŞTİRİLMELİ:

| Kolye | Draft ID | 925 Sterling Silver (tüm zincir/boy varyantları) | Micro Gold Plated | SKU |
|---|---|---|---|---|
| Hayat Güzeldir | [4640063098](https://www.etsy.com/your/shops/me/listing-editor/edit/4640063098) | 20.758,29 TL (Y 202,69×2) | 25.147,76 TL (Y 245,55×2) | Hayat Güzeldir Antik Sikke Kolye |
| Spartan | [4640069541](https://www.etsy.com/your/shops/me/listing-editor/edit/4640069541) | 20.758,29 TL (Y 202,69×2) | 25.147,76 TL (Y 245,55×2) | Spartan Kolye |
| Kuru Kafa Zırhlı | [4640069413](https://www.etsy.com/your/shops/me/listing-editor/edit/4640069413) | 19.745,42 TL (Y 192,8×2) | 23.796,92 TL (Y 232,36×2) | Kuru Kafa Zırhlı Kolye |
