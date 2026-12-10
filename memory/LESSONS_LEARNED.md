# LESSONS_LEARNED
| Tarih | Ders | Kaynak | Uygulandığı yer |
|---|---|---|---|
| 2026-12-10 | Sheet'te başlık birimi ile hücre birimi farklı olabilir (D/F "cm" başlıklı ama "25mm" girilmiş). Birimi hücreden oku, başlığa körü körüne güvenme; çelişkiyi sor. | Sheet taraması | sheet_scan.py, ZIP-02, K08 |
| 2026-12-10 | SKU son eki varyantı göstermeyebilir (satır 5, 18). Eşleştirme H (Varyant) sütunu üzerinden yapılır. | Sheet taraması | price_match.py, ZIP-07, K24/K25 |
| 2026-12-10 | Bir ürünün iki varyant satırı arasında boş satır olabilir (53, 55). Gruplama satır komşuluğuna değil linke göre yapılır. | Sheet taraması | sheet_scan.py |
