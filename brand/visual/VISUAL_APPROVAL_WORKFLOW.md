# VISUAL_APPROVAL_WORKFLOW — Görsel üretim ve onay akışı
Kaynak: ZIP-03 prompt §17–18, §24.

| Aşama | İş | Çıktı | Onay |
|---|---|---|---|
| 01 | Kaynak teslimi (ZIP-02'den) | 00_ORIGINAL_SOURCES/SOURCES.md | |
| 02 | Gerçek fotoğraf incelemesi | PRODUCT_SOURCE_INVENTORY.md | |
| 03 | Ürün detay envanteri | (aynı dosya) | |
| 04 | Koleksiyon + sahne kiti | VISUAL_CONCEPT.md | |
| 05 | Görsel konsept | VISUAL_CONCEPT.md | |
| 06 | Envanter + konsept onayı | | **Samet** |
| 07–08 | HERO + onay | SKU_01_HERO_V01.jpg → _APPROVED | **Samet** |
| 09–10 | Diğer görseller tek tek | _Vnn → _APPROVED | **Her görsel ayrı** |
| 11 | Gümüş set tamam | | |
| 12 | Altın kaplama seçenekleri | | **Samet** |
| 13 | Bilgi kartı kontrolü | | |
| 14 | Video hazırlığı | SKU_PRODUCT_VIDEO.mp4 | |
| 15 | Bağımsız görsel QC | SKU_VISUAL_QC.md + CONTACT_SHEET | ZIP-05 |
| 16 | Nihai 2000×2000 JPG | 09_FINAL_ETSY_IMAGES/ | |
| 17 | ZIP paketi | SKU_ETSY_IMAGES_2000x2000.zip | |
| 18 | ZIP-06'ya teslim | | |

Kurallar: Onaylanmamış görsel final klasörüne girmez. Onaylı dosya izinsiz değişmez. Toplu üretim ancak Samet izin verirse.

## Kısa komutlar (Samet)
"Sıradaki ürünün görsellerini hazırla" · "Ürün envanterini çıkar" · "Konsepti hazırla" · "Hero oluştur" · "Onaylıyorum" · "Devam" · "Tekrar" · "Altın versiyonunu hazırla" · "Görselleri kontrol et" · "ZIP paketini hazırla" · "Sonraki ürün" — anlamları ZIP-03 prompt §24.

## TEKRAR prosedürü
Orijinal gerçek fotoğrafa dön → hatanın nedenini yaz → prompt/kompoziti düzelt → yeniden üret (piksel koruma) → hatanın giderildiğini kontrol et → V(n+1) olarak onaya sun.
