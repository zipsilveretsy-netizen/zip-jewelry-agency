# DATA_SOURCES — Merkezi veri kaynakları

| # | Kaynak | Bağlantı | Sahibi | Ajans yetkisi | Okuma yöntemi |
|---|---|---|---|---|---|
| 1 | Google Sheets "Ürünler" | https://docs.google.com/spreadsheets/d/1XWa05cFdsSm5gU4LZgmoBx7mpD-gG4Rg4xiHka1cpa8/edit?gid=0 | Firma sahibi | SALT OKUMA + Active doğrulanan ürünlere sarı işaretleme (D-020) | `python3 automation/scripts/sheet_scan.py --download` |
| 2 | Google Drive ham arşiv | https://drive.google.com/drive/folders/1ZivSaNfwwikuY2zer3Ff2lvNublGHxu7 | Firma sahibi | SALT OKUMA; taşıma/silme yasak | `https://drive.google.com/embeddedfolderview?id=<KLASÖR_ID>` ile liste |
| 3 | Web sitesi | https://zipjewelrydesign.com/ | Marka | SALT OKUMA | Ürün sayfası HTML → JSON-LD + __NEXT_DATA__ açıklaması |
| 4 | ChatGPT proje "zipjewelrydesign" | (bağlantılar bekleniyor) | Samet | Erişim yok | Promptlar `templates/` altına kopyalanacak |
| 5 | Etsy Shop Manager | https://www.etsy.com/your/shops/me/dashboard | Mağaza | Erişim yok | Q-04 |

## Google Sheets yapısı (2026-12-10 doğrulandı)
- Sekmeler: `Sayfa1`, `Etsy Ayarları`.
- Satır 1 başlık. Satır 3–4 **örnek satır** ("A Ürünü", linksiz) → atla.
- Her ürün = aynı linke sahip **2 satır**: `925 Ayar Gümüş` + `Mikro Altın Kaplama` (H sütunu).
- **Sarı = `FFFFFF00`**, A–Y bütün satıra, iki varyant satırına birlikte uygulanmış (gözlem; kural olarak Q-09 ile doğrulanacak).
- Boyanmamış satırlarda bazı hücreler beyaz (`FFFFFFFF`) dolgulu — bu "boyanmamış" sayılır.
- Sütunlar A–Y: master prompt §7 Aşama 03 ile birebir. M ve N–Y **formül**. 
  - M = I + (varyant Mikro Altın ise J) + K + L
  - Y = ROUNDUP((M + listeleme + ödeme sabit + günlük reklam/tahmini sipariş + diğer sabit) / (1 − hedef marj − işlem kom. − ödeme oranı − düzenleyici − offsite − diğer oransal), 2)
  - ⚠️ Y formülü Offsite Ads (%15) oranını **her siparişte** düşüyor → fiyat, offsite'lı en kötü senaryoya göre hesaplanıyor. Değiştirilmez; ZIP-07 raporlarında belirtilir.
- Birimler: D "Derinlik (cm)", E "Genişlik (mm)", F "Yükseklik (cm)", G "Ağırlık (g)" — ancak hücreler "12mm", "25mm", "12gram" gibi birimli metin. Q-07.

## Etsy Ayarları sekmesi (2026-12-10 değerleri)
| Parametre | Değer | Not |
|---|---|---|
| Hedef Net Kâr Marjı | 0.40 | |
| Günlük Etsy Ads ($) | 5 | |
| Tahmini Günlük Sipariş | 5 | |
| Etsy İşlem Komisyonu | 0.065 | |
| Ödeme İşleme Oranı | 0.065 | Ülkeye göre değişir |
| Ödeme Sabit Ücreti ($) | 0.274 | 14 TL / kur |
| Listeleme Ücreti ($) | 0.20 | |
| Düzenleyici İşlem Ücreti | 0.0167 | Türkiye |
| Offsite Ads Oranı | 0.15 | Yalnız offsite siparişlerde gerçekleşir |
| Diğer Oransal / Sabit | 0 / 0 | |
| Vergi | Hariç | |
| USD/TRY | 51.097 | |

## Drive yapısı (2026-12-10)
Ana klasörde: Ejderha Yüzüğü, Flora Tanrıçası Yüzük, Mucizevi Madalyon, Mühür Kolye, Saint Mark Aslanı Yüzüğü, Valkyrie Yüzük, Vitruvius Kolye, Örtülü Vestal Kolye, `yapılanlar` (29 alt klasör — sarı ürünlerle örtüşüyor).
Ürün klasörleri: iPhone çekimi `IMG_XXXX.HEIC` foto + `IMG_XXXX.MOV` video. HEIC → JPG dönüşümü gerekecek (orijinal korunur).
Klasör ID'leri: `operations/PRODUCT_REGISTRY.json`.

## Web sitesi (ikas altyapısı)
- Ürün JSON-LD: ad, kısa açıklama, görseller (cdn.myikas.com, /1080/ yerine /3840/ ile en yüksek çözünürlük), TRY fiyat.
- Uzun açıklama sayfa verisinde HTML olarak.
- ⚠️ Web sitesi görsellerinin bir kısmı dosya adına göre yapay zekâ üretimi olabilir (örn. "ultra-realistic-studio-jewelry-product-…webp"). Web görseli **otomatik olarak gerçek fotoğraf sayılmaz**.
