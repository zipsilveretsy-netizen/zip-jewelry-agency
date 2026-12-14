# ZIP-TASK-13 — Haftalık gidişat ve yönlendirme raporu
Karar: D-045 (Samet, 2026-12-14: "her hafta tarasın ve bilgi versin bizi yönlendirsin"). Departman: ZIP-12 Analiz (+ZIP-11 Pazarlama, ZIP-07 Finans görüşü).
Zaman: her Pazartesi 09:00 (Europe/Istanbul), önceki 7 günü (Pzt–Paz) kapsar. **SALT OKUMA** — Etsy'de, Sheet'te, Pinterest'te hiçbir şey değiştirilmez.

## Veri kaynakları (yalnız bunlar; olmayan veri uydurulmaz)
1. Etsy resmi API (D-028/D-032): `automation/scripts/etsy_stats_snapshot.py` ve `etsy_api.py` — aktif/taslak sayısı, ilan bazlı görüntülenme ve favori, mağaza satış/favori/yorum sayısı. Haftalık fark: `operations/analytics/listings_<tarih>.json` günlük kayıtlarından (hafta başı vs hafta sonu).
2. Günlük raporlar: `reports/daily/<tarih>/STORE_PERFORMANCE_DAILY.md`, `ZIP-API-ANALYTICS.md`, `ZIP-TASK-01*.md`.
3. Siparişler: `private/customer/` kayıtları + Samet'in kâr tablosu bilgileri (D-031). API sipariş okuyamıyor (receipts 403).
4. Pinterest: `operations/pinterest/PIN_LOG.md`, `pinned_ids.txt`.
5. Ürün hattı: `operations/PRODUCT_REGISTRY.json`, Sheet boyanmamış ürün sayısı (`sheet_scan.py --download`, salt okuma).
6. Reklam / ziyaret / trafik kaynağı: API vermez → Samet ekran görüntüsü gönderdiyse (`reports/ads/` veya sohbet notu) kullan; yoksa "veri yok — Samet'ten Etsy Ads 7 gün ekran görüntüsü iste" yaz.
7. Rakip/pazar: WebSearch (en çok 5 arama), yalnız kaynaklı bilgi.

## Rapor: `reports/weekly/<YYYY>-W<hafta>.md` (Türkçe, sade)
1. **Özet (3 satır):** hafta iyi mi kötü mü, en önemli tek bulgu, en önemli tek öneri.
2. **Sayılar** (bu hafta / geçen hafta / fark): aktif ilan, yeni ilan, görüntülenme, favori, satış, yorum, Pinterest pin.
3. **Kazananlar:** en çok görüntülenen/favorilenen 5 ilan + satanlar; ortak tema (koleksiyon, ürün tipi, fiyat aralığı).
4. **Sorunlu ilanlar:** 7+ gündür aktif ve 0–2 görüntülenme alan ilanlar (kapak, başlık, etiket öneriyle).
5. **Sipariş ve müşteri:** gelen/kargodaki/teslim siparişler, bekleyen mesaj/yorum isteği.
6. **Reklam:** veri varsa harcama, tıklama, ROAS, para yakan ilanlar; yoksa ne gerektiği.
7. **Yönlendirme — gelecek hafta için en çok 5 öneri**, önem sırasıyla; her biri: ne, neden (veri), kim yapar (ajans/Samet), beklenen etki. Öneri ≠ karar (Kural 13): canlı değişiklik gerektirenler `approvals/APPROVAL_QUEUE.md`'ye ONAY BEKLİYOR olarak yazılır.
8. **Geçen haftanın önerileri ne oldu:** uygulandı / bekliyor / vazgeçildi.

## Kurallar
Uydurma sayı yok; API vermiyorsa "hesaplanamaz". HTTP hatası/429 → dur, rapor ilk satırı "KIRMIZI:". Log: `logs/runs/ZIP-TASK-13.jsonl`. Bitişte commit + push. Son satır "Senden bekleyen:".
