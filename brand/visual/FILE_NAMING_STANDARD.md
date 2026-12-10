# FILE_NAMING_STANDARD — Görsel dosya isimlendirme
SKU = Sheet C sütunundaki 925 SKU'sunun ASCII hali, varyant eki olmadan (ör. `Valkyrie Yüzük-925` → `VALKYRIE-YUZUK`). SKU belirsizse slug büyük harf kullanılır ve not düşülür.

| Tür | Desen | Örnek |
|---|---|---|
| Taslak sürüm | SKU_NN_AD_Vnn.jpg | VALKYRIE-YUZUK_01_HERO_V01.jpg |
| Onaylı | SKU_NN_AD_APPROVED.jpg | VALKYRIE-YUZUK_01_HERO_APPROVED.jpg |
| Nihai (Etsy) | SKU_NN_AD.jpg | VALKYRIE-YUZUK_01_HERO.jpg |
| Video | SKU_PRODUCT_VIDEO.mp4 | |
| QC | SKU_VISUAL_QC.md | |
| Temas sayfası | SKU_CONTACT_SHEET.jpg | |
| Paket | SKU_ETSY_IMAGES_2000x2000.zip | |
| Şeffaf PNG | SKU_PNG_<kaynakfoto>.png | VALKYRIE-YUZUK_PNG_IMG_3370.png |
| Boş sahne | SKU_SCENE_<amaç>_Vnn.png | VALKYRIE-YUZUK_SCENE_HERO_V01.png |
| Altın simülasyon | SKU_NN_AD_GOLDSIM_Vnn.jpg | |

## Ürün klasöründe görsel çalışma alanı
`products/<slug>/VISUAL_PRODUCTION/` (ZIP-03 prompt §8): 00_ORIGINAL_SOURCES · 01_WEBSITE_IMAGES · 02_DRIVE_RAW_IMAGES · 03_REAL_VIDEO · 04_TRANSPARENT_PNG · 05_EMPTY_AI_SCENES · 06_COMPOSITE_WORK · 07_INFORMATION_CARDS · 08_APPROVAL_PREVIEWS · 09_FINAL_ETSY_IMAGES · 10_QUALITY_CONTROL · 11_EXPORT_ZIP
Çift kopya olmasın diye: ham kaynaklar ürün kökündeki `01_/02_/03_` klasörlerinde (ZIP-02) tek kopya durur; VISUAL_PRODUCTION içindeki 01/02/03 yalnız `SOURCES.md` referans dosyası içerir. Onaylı nihai set `VISUAL_PRODUCTION/09_FINAL_ETSY_IMAGES/` → ZIP-06 için `07_FINAL_ETSY_IMAGES/` de kopyalanır.

## Görsel kaynak türleri
REAL_PHOTO · REAL_PHOTO_EDITED · REAL_VIDEO · TRANSPARENT_PRODUCT_PNG · AI_EMPTY_SCENE · REAL_PRODUCT_COMPOSITE · INFORMATION_CARD · FINISH_SIMULATION · WEBSITE_IMAGE (D-011) · AI_MOCKUP (D-012) · PHOTO_MOTION · AI_VIDEO · UNVERIFIED (kaynağı belirsiz)

V4 nihai adları: `VISUAL_STANDARD_V4.md` tablosundaki Dosya sütunu (SKU_01_HERO … SKU_12_ORDER_CARE, SKU_13_RAW …).
