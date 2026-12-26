# ZIP-TASK-17 — Haftalık Etsy Ads ilan kontrolü (D-054)

Samet (2026-12-26): "bunu görevlendirme yaparak yapabilir misin, her hafta düzenli bakabilecek misin" + "Kurallara göre kendin uygula".
Zaman: her pazartesi, Samet "reklamlara bak" dediğinde elle (2026-12-26; zamanlayıcı zip-task-17-ads-weekly KAPALI). Departman: ZIP-11 (analiz) + ZIP-06 (uygulama).

## Akış
1. `git pull`. ETSY_LIVE_LOCK başkasındaysa en çok 3×30 dk bekle; alınamazsa koşuyu atla ve not düş. Kilidi al (`task_lock.py etsy-lock --owner ZIP-00`), commit+push.
2. Claude in Chrome ile **yalnız** Etsy Ads paneli: `etsy.com/your/shops/me/advertising` → tarih aralığı "Son 30 gün" → ilan tablosunu oku (gösterim, tıklama, tıklama oranı, harcama, sipariş, gelir/ROAS). Hız kuralları: tek sekme, sayfalar arası ≥20 sn, ≤60 sayfa. CAPTCHA / 429 / unusual activity → dur, KIRMIZI.
3. Kurallar (son 30 gün, ilan bazında):
   | Durum | İşlem |
   |---|---|
   | ≥500 gösterim ve tıklama oranı <%1 | reklamdan çıkar |
   | ≥40 tıklama ve 0 sipariş | reklamdan çıkar |
   | reklamdan çıkarılmış ilana organik sipariş geldi | reklamı yeniden aç |
   | sezonu geçmiş ürün (ör. tatile özel) | reklamdan çıkar |
   | eşiklerin altındaki ilanlar | DOKUNMA |
   Tek koşuda en çok 10 ilan değişikliği; aynı ilan iki hafta üst üste açılıp kapatılmaz.
4. Uygulama: Ads panelinde ilanın reklam anahtarı (Advertise on/off). **Bütçe, strateji, kampanya ayarı DEĞİŞMEZ** (bütçe kararları ayrı: A-056, 5 Ocak). Her değişiklikten sonra satırı yeniden okuyup doğrula.
5. Kayıt: `operations/ads/ADS_STATE.json` (ilan → durum, tarih, neden; .bak→.tmp→taşı), `reports/daily/<tarih>/ZIP-TASK-17.md` (CLAUDE.md §8; ilk satır KIRMIZI gerekiyorsa), `logs/runs/ZIP-TASK-17.jsonl`, CHANGELOG. Kilidi bırak, commit+push.
6. Samet'e 3–5 satır Türkçe özet: kapatılan/açılan ilanlar ve nedenleri, 30 günlük harcama, reklam siparişi, ROAS. Son satır "Senden bekleyen:".

## Sınırlar
- Yalnız ilanın reklam aç/kapat anahtarı (Samet'in kalıcı onayı, D-054). Fiyat, ilan metni, bütçe, kupon değişmez.
- Veri yetersizse (eşiklere ulaşan ilan yoksa) hiçbir şey değiştirilmez, yalnız rapor.
