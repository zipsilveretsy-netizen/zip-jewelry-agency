# ZIP-TASK-03 — Daily Discount & Campaign Management (00:00 gece sırası #2)
Sorumlu: ZIP-11 + ZIP-07. **Mod: SALT OKUMA + ÖNERİ** (D-018 çelişki çözümü). Kampanya/kupon oluşturma, değiştirme, bitirme YOK.

1. Etsy Marketing → Sales and discounts: aktif/planlı/biten kampanyalar; ad, oran, başlangıç/bitiş, kapsam (ilan sayısı), çakışmalar.
2. Kalıcı %45 indirim (Q-37) hâlâ aktif mi? Gerçek bitiş tarihi var mı?
3. Etsy'nin güncel kurallarını Help Center'dan oku (sales, countdown/"ends in" gösterimi, tekrar eden indirimler) ve özetle; kaynak URL'si ile.
4. Kârlılık: Sheet Y (taban fiyat, USD) ile mevcut indirimli satış fiyatını karşılaştır; zarar eden ilan var mı?
5. Öneri (yalnız öneri, APPROVAL_QUEUE'ya): gerçek ve dürüst bitiş tarihli takvim (ör. haftalık/ayda birkaç gün), kod formatı `ZIPDAILYYYYYMMDD`, oran yalnız **%40–%45** aralığında (D-019); kârlılık: indirimli fiyat ≥ Sheet Y × kur olmalı, değilse önerme. Mevcut kalıcı %45 ile üst üste binecek öneri yapma. Sürekli yenilenen 24 saatlik geri sayım **önerilmez** (sahte aciliyet).
Rapor: aktif kampanya · kod · oran · başlangıç · bitiş · kapsam · geri sayım durumu (Etsy'de gerçekten görünüyor mu) · tahmini kârlılık · önceki kampanya sonucu · politika kontrolü · hatalar · sonraki öneri. Kayıt: `memory/DAILY_CAMPAIGN_LOG.md`.
