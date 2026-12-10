---
name: zip-new-product-check
description: Google Sheets "Ürünler" tablosunda sıradaki boyanmamış (sarı olmayan) gerçek ürünü bulur, veri sorunlarını listeler ve görev kuyruğuna önerir. "Yeni ürün var mı", "sıradaki ürün", "sheet kontrol" isteklerinde kullan. Salt okuma.
---
# Yeni ürün kontrolü (Aşama 01 — ZIP-02/ZIP-00)
1. `python3 automation/scripts/sheet_scan.py --download` (indirilen kopya `backups/sheet-snapshots/` altına tarihli kaydedilir).
2. Çıktıdan ilk `BOYANMAMIŞ` ürünü al. Sarı ürünleri, örnek satırları (link yok) ve boş satırları atla — betik bunu yapar; sonucu yine gözle kontrol et.
3. `operations/PRODUCT_REGISTRY.json` ile karşılaştır: ürün zaten kayıtlı ve aktif bir durumdaysa yeniden kuyruğa alma.
4. Etsy mükerrer kontrolü (K03) — Etsy erişimi yoksa `ONAY BEKLİYOR` yaz ve Samet'e sor. Erişim yoksa "Etsy'de yok" deme.
5. Yeni ürünü registry'e `NEW_PRODUCT` olarak ekle, `TASK_QUEUE.json`'a ZIP-02 görevi aç.
6. Betiğin bildirdiği veri sorunlarını (SKU-varyant çelişkisi, birim, boş fiyat) `memory/OPEN_QUESTIONS.md`'ye işle.
7. Sheet'e asla yazma.
