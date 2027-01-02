# ZIP-TASK-03 — Daily Discount & Campaign Management (00:00 gece sırası #2)
Sorumlu: ZIP-11 + ZIP-07. **Mod: SINIRLI UYGULAMA** (D-023/5, 2026-12-11): mağaza geneli satış kampanyasını %40–45 aralığında oluşturabilir/güncelleyebilir. Kupon oluşturma YOK (Samet). Bariyerler aşağıda.

1. Etsy Marketing → Sales and discounts: aktif/planlı/biten kampanyalar; ad, oran, başlangıç/bitiş, kapsam (ilan sayısı), çakışmalar.
2. Kalıcı %45 indirim (Q-37) hâlâ aktif mi? Gerçek bitiş tarihi var mı?
3. Etsy'nin güncel kurallarını Help Center'dan oku (sales, countdown/"ends in" gösterimi, tekrar eden indirimler) ve özetle; kaynak URL'si ile.
4. Kârlılık: Sheet Y (taban fiyat, USD) ile mevcut indirimli satış fiyatını karşılaştır; zarar eden ilan var mı?
5. Uygulama (D-023/5): aktif mağaza satışı yoksa veya biterse → `ZIPDAILYYYYYMMDD` adıyla, %40–45 (kârlılık şartını sağlayan en yüksek oran değil; varsayılan %45, zarar riski varsa düşür), **gerçek 24 saatlik** başlangıç/bitişle oluştur; Etsy'de aktif olduğunu doğrula; `DAILY_CAMPAIGN_LOG.md`'ye yaz. Mevcut süresiz %45 aktifken yeni kampanya açma, yalnız raporla (Q-37). Önceki kural metni (referans): gerçek ve dürüst bitiş tarihli takvim (ör. haftalık/ayda birkaç gün), kod formatı `ZIPDAILYYYYYMMDD`, oran yalnız **%40–%45** aralığında (D-019); kârlılık: indirimli fiyat ≥ Sheet Y × kur olmalı, değilse önerme. Mevcut kalıcı %45 ile üst üste binecek öneri yapma. Sürekli yenilenen 24 saatlik geri sayım **önerilmez** (sahte aciliyet).
Rapor: aktif kampanya · kod · oran · başlangıç · bitiş · kapsam · geri sayım durumu (Etsy'de gerçekten görünüyor mu) · tahmini kârlılık · önceki kampanya sonucu · politika kontrolü · hatalar · sonraki öneri. Kayıt: `memory/DAILY_CAMPAIGN_LOG.md`.

**D-058 (2027-01-02):** 15 günlük %45 satış ZIP15DAYS45JAN (3–17 Ocak 2027) aktif. Bu süre boyunca yeni günlük kampanya AÇMA; yalnız aktif olduğunu doğrula ve raporla. 17 Ocak'ta bitince (18 Ocak'tan itibaren) normal günlük kampanyaya (ZIPDAILY, %45, 24 saat) otomatik devam et (Samet, 2027-01-02). Otomatik teklif kodları: CARTJAN50, FAVEJAN50, SHOPJAN50, THANKSJAN50 (%50); eskiler (ABAN50/FAV50/SHOP50/THANK50) durduruldu.
