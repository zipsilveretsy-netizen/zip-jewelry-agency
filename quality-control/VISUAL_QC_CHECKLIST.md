# SKU_VISUAL_QC.md — <Ürün> (<SKU>)
Kontrol eden (üretimden bağımsız): <isim> · Tarih: <YYYY-MM-DD> · Aktif sistem: V3 / V2
Durumlar: PASS · FAIL · NOT APPLICABLE · PENDING APPROVAL · ⚑ kritik (FAIL → ZIP-06'ya teslim yok)
Kontroller tam çözünürlükte yapılır; CONTACT_SHEET tek başına yeterli değildir.

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| V01 ⚑ | Doğru ürün kaynakları kullanılmış | | |
| V02 ⚑ | Ürün adı ve SKU doğru | | |
| V03 | Google Drive klasörü doğru | | |
| V04 | Gerçek ürün fotoğrafları arşivlenmiş | | |
| V05 | Gerçek ürün videosu arşivlenmiş | | |
| V06 ⚑ | Ürün geometrisi korunmuş | | |
| V07 ⚑ | Ürün dış hatları korunmuş | | |
| V08 ⚑ | Ürün kalınlığı korunmuş | | |
| V09 ⚑ | Ürün oranları korunmuş | | |
| V10 ⚑ | Gravürler birebir korunmuş | | |
| V11 ⚑ | Semboller doğru | | |
| V12 ⚑ | Ürün üzerindeki yazılar doğru | | |
| V13 ⚑ | Taş sayısı ve konumu doğru | | |
| V14 | Metal dokusu gerçekçi | | |
| V15 ⚑ | Oksitli alanlar korunmuş | | |
| V16 ⚑ | Ürün üzerinde sahte damga yok | | |
| V17 ⚑ | Görünmeyen ürün detayları uydurulmamış | | |
| V18 | Gerçek elde çekilmiş fotoğraf doğru | | |
| V19 | Makro görsel gerçek üründen türetilmiş | | |
| V20 | Yan profil gerçek ürüne ait | | |
| V21 | Lifestyle sahnesi koleksiyona uygun | | |
| V22 | Temas gölgeleri doğal | | |
| V23 | Perspektif doğru | | |
| V24 | Ürün kadrajı uygun | | |
| V25 | Görseller kare 1:1 (validate_images.py) | | |
| V26 | Nihai çözünürlük doğru (validate_images.py) | | |
| V27 | JPG dosyaları açılıyor (validate_images.py) | | |
| V28 | Renk profili sRGB (validate_images.py) | | |
| V29 | Bilgi kartları İngilizce | | |
| V30 ⚑ | Teknik ölçüler doğru | | |
| V31 ⚑ | Ölçü birimleri doğru | | |
| V32 ⚑ | Ağırlık bilgisi doğru | | |
| V33 | Ürün hikâyesi doğru | | |
| V34 | Yüzük ölçüsü tablosu onaylı | | |
| V35 ⚑ | Gümüş varyant doğru | | |
| V36 ⚑ | Mikro altın kaplama varyantı doğru | | |
| V37 ⚑ | Gerçek fotoğraf ve simülasyon ayrımı yapılmış | | |
| V38 | Üretim süresi doğru | | |
| V39 | Kargo tahmini doğru | | |
| V40 | Bakım talimatları doğru | | |
| V41 ⚑ | Önceki üründen kalan görsel yok | | |
| V42 ⚑ | Önceki üründen kalan metin yok | | |
| V43 ⚑ | Etsy görsel politikası kontrol edilmiş | | |
| V44 | Görsel sıralaması doğru | | |
| V45 | Gerçek ürün videosu doğru | | |
| V46 ⚑ | Görsel onayları tamamlanmış | | |
| V47 | Nihai ZIP paketi kontrol edilmiş | | |

**Sonuç:** TESLİME HAZIR / REVİZYON (görsel no + neden)

## V4 ek kontroller (D-009/D-011/D-012)
| No | Kontrol | Sonuç | Not |
|---|---|---|---|
| V48 ⚑ | 03 numara düzenlenmemiş gerçek foto (yalnız kırpma/boyut/format) | | |
| V49 ⚑ | AI_MOCKUP sayısı ≤3 ve 01/03/05/kartlarda yok | | |
| V50 ⚑ | Her AI_MOCKUP referansla yan yana: figür/sembol/gravür birebir | | |
| V51 ⚑ | AI_MOCKUP'ta eklenmiş taş/yazı/damga yok; görünmeyen yüzey uydurulmamış | | |
| V52 | AI_MOCKUP ölçeği Sheet genişliğiyle tutarlı | | |
| V53 ⚑ | Video kaynağı etiketli (REAL_VIDEO / PHOTO_MOTION / onaylı AI_VIDEO) | | |
| V54 | Açıklamada YZ görsel beyan satırı var (AI_MOCKUP kullanıldıysa) | | |
