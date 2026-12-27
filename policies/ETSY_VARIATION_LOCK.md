# ETSY_VARIATION_LOCK — Varyant kilidi (EN KRİTİK KURAL)

Geçerlilik: Bütün ekip üyeleri, bütün ajanlar. İhlal = işlemi DURDUR + ERROR_LOG + Samet'e `KIRMIZI:` rapor.

## Yapı
Her ilanda iki materyal varyantı: **925 Ayar Gümüş / 925 Sterling Silver** ve **Mikro Altın Kaplama / Micro Gold Plated**. Mevcut isimler, sıra, yüzük ölçüleri, kombinasyonlar, fiyatlandırma yöntemi, stok ve görünürlük ayarları korunur. (Mevcut Etsy üzerindeki tam yapı henüz kayıt altına alınmadı → ilk Etsy erişiminde `policies/variation_baseline.json` olarak kaydedilecek.)

## İZİN VERİLEN tek işlem
Yeni ürün taslağında, Samet'in **onayladığı** fiyatları ilgili mevcut varyant alanlarına girmek.

## YASAK
Varyant silme · yeni materyal varyantı ekleme · isim değiştirme · sıra değiştirme · yüzük ölçülerini değiştirme · kombinasyon değiştirme · seçenek azaltma/artırma · fiyatlandırma yöntemini değiştirme · izinsiz stok/görünürlük değişikliği · gerçek altın varyantı ekleme.

## Prosedür (her fiyat girişinde)
1. `ETSY_LIVE_LOCK` al.
2. Varyant ekranının **önce** durumunu kaydet (ekran görüntüsü + tablo: varyant adı, seçenek, fiyat, stok, görünürlük) → `products/<slug>/09_ETSY_PUBLISHED/variation_before.*`
3. `python3 automation/scripts/price_match.py <slug>` çıktısındaki eşleşmeyi kullan: **925 → silver fiyatı, Micro Gold → gold fiyatı**. SKU son ekine güvenme, H (Varyant) sütununa güven.
4. Fiyatları gir. Kaydet.
5. Sayfayı yeniden aç; **sonra** durumunu kaydet → `variation_after.*`
6. Önce/sonra karşılaştır: fiyat dışında tek bir alan değiştiyse → DURDUR, geri alma için Samet'e bildir.
7. Gümüş fiyatı < Altın kaplama fiyatı olmalı (sağlama kontrolü); değilse DURDUR.
8. Kilidi bırak, sonucu KONTROL.md K24–K27'ye işle.


## İstisna — D-055 (2026-12-27)
Material & Finish seçeneğine yalnız `14K Solid Gold`, `18K Solid Gold`, `24K Solid Gold` değerleri eklenebilir (mevcut değerlerin sonuna). Mevcut değerler, ölçüler, sıra ve gümüş/kaplama fiyatları değişmez. Araç: `automation/scripts/solid_gold.py`.
