# ZIP-API-ANALYTICS — Günlük performans + Pazar SEO (her gün 00:30, D-037)
Sorumlu: ZIP-12 (analiz) + ZIP-01 (rakip) + Pazar ZIP-04 (SEO). **Salt okuma; Etsy'de hiçbir değişiklik yok.**
**Etsy'ye Chrome ile GİRİLMEZ (D-028).** Etsy verisi yalnız resmi API: `automation/scripts/etsy_stats_snapshot.py`. Rakip araştırması yalnız WebSearch ile (Etsy sayfası açılmaz).
Bu görev ZIP-TASK-04 ve ZIP-TASK-06'nın API ile yapılabilen kısmıdır. API'nin VERMEDİĞİ veriler: ziyaret (visits), trafik kaynakları, reklam, sipariş/gelir (transactions_r izni yok) → raporda "hesaplanamaz (API vermiyor)" yaz, uydurma.

## Her gün
1. `git pull`. `PYTHONUTF8=1 python automation/scripts/etsy_stats_snapshot.py <bugün>` (Europe/Istanbul tarihi). HTTP hatası / 429 → dur, KIRMIZI.
2. `reports/daily/<tarih>/STORE_PERFORMANCE_DAILY.md`: toplam görüntülenme/favori ve önceki güne farkı; en çok görüntülenen 5 ilan; görüntülenme alıp favori almayan ilanlar; son 7 günde yayınlanan ilanların ilk performansı; favori oranı = favori/görüntülenme×100 (payda 0 → hesaplanamaz). Görüntülenme sayıları ilanın ömür boyu toplamıdır; günlük değer = fark.
3. Haftanın günü sırasıyla rakip kategorisi (Pzt sterling silver rings · Sal signet rings · Çar mythology jewelry · Per religious jewelry · Cum gothic/historical · Cmt silver pendants · Paz men's jewelry): WebSearch ile ≤5 arama; fiyat aralığı, başlık yapısı, görsel/koleksiyon yaklaşımı. Kopyalama yok, doğrulanamayan satış sayısı yazılmaz → `COMPETITOR_INTELLIGENCE_DAILY.md`.
4. `SALES_GROWTH_RECOMMENDATIONS.md`: bugün yapılabilecek en önemli 3 işlem (etki/risk/öncelik, ilgili departman). Hepsi ÖNERİ; canlı değişiklik Samet'in işi.
5. Kısa özet → `memory/DAILY_STORE_PERFORMANCE.md` ve `memory/COMPETITOR_INTELLIGENCE.md` (tarihli satır).

## Pazar ek (ZIP-TASK-06 API kısmı)
6. `operations/analytics/listings_<tarih>.json`'dan tüm aktif ilanlar: başlık ≤140 ve ≤15 kelime, 13 tag, tag ≤20 karakter, mükerrer tag, bölüm boş mu → teknik hatalar (D sınıfı).
7. ≥30 günlük ve görüntülenmesi düşük ilanlar (C) için en fazla 5 öneri; ilan başına tek değişken; mevcut metni `reports/seo/backup/<listing_id>_<tarih>.md`'ye yedekle; öneri `approvals/APPROVAL_QUEUE.md`'ye. Canlı başlık/tag değişikliği YAPILMAZ.
8. `memory/SEO_CHANGE_HISTORY.md` ve `memory/WEEKLY_AGENCY_REVIEW.md` güncelle.

## Bitiş
`logs/runs/ZIP-API-ANALYTICS.jsonl` başlangıç/bitiş; `operations/analytics/` + raporlar commit + push. Rapor CLAUDE.md §8, kısa; son satır "Senden bekleyen:".
