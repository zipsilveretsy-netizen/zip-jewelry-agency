---
name: zip-collect-sources
description: Bir ürün için web sitesi açıklaması/görselleri, Sheet teknik verileri ve Drive ham foto/videolarını toplayıp products/<slug>/ klasörünü kurar (Aşama 02–06). "Kaynakları topla", "ürün klasörü oluştur" isteklerinde kullan.
---
# Kaynak toplama (ZIP-02)
1. Görevi kilitle: `python3 automation/scripts/task_lock.py claim <task_id> --owner <isim>` → commit+push.
2. `cp -r templates/product-folder products/<slug>` (klasör varsa üzerine yazma).
3. **Web**: Ürün sayfasını indir; JSON-LD'den `name`, `description`, `image[]`; `__NEXT_DATA__`'dan uzun açıklama. Metni **birebir** `00_SOURCE/website_original_tr.md`'ye kaydet (kaynak URL + tarih). Görselleri `/3840/` çözünürlükle `01_WEBSITE_IMAGES/`'e indir. Dosya adı "ultra-realistic", "ai", "render" vb. içeriyorsa `possibly_ai` olarak işaretle — gerçek foto sayma.
4. **Sheet**: registry'deki satırlardan D–G (ham metin + yorumlanmış değer + birim), H, SKU, Y → `04_PRODUCT_DATA/product.json`. Tire/boş = `null`. Başlık birimi ile hücre birimi çelişirse not düş (Q-07).
5. **Drive**: `https://drive.google.com/embeddedfolderview?id=<id>` ile listele; klasör adı ↔ ürün adı eşleşmesini doğrula. Dosyaları `02_DRIVE_RAW_IMAGES/` ve `03_REAL_VIDEO/`'ya **orijinal adla** indir; hash (sha256) kaydet. Drive'da hiçbir şeyi taşıma/silme.
6. `templates/PRODUCT_CARD.md`'yi doldur → `products/<slug>/PRODUCT_CARD.md`.
7. Durum: eksik yoksa `SOURCE_READY`, varsa `MISSING_INFORMATION` (eksikler listesiyle). Registry history'ye yaz, kilidi bırak, teslim raporu ver.
