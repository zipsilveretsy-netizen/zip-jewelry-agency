# Zamanlı görev ortak kuralları (D-018) — her koşu önce bunu uygular
Depo: C:\Users\Administrator\zip-jewelry-agency · Saat dilimi: Europe/Istanbul (PC: Turkey Standard Time, UTC+3).

## Başlangıç
1. `git pull`. `CLAUDE.md`, `memory/AGENCY_STATUS.md`, `memory/OPEN_QUESTIONS.md` oku.
2. Görevin kendi dosyasını (`automation/tasks/ZIP-TASK-XX.md`) oku; `logs/runs/<TASK>.jsonl` son satırına bak — yarım kalmış koşu varsa **kaldığı yerden** devam et (aynı taslak/mesaj/kupon ikinci kez üretilmez).
3. Koşu başlangıcını `logs/runs/<TASK>.jsonl`'e ekle: `{"task","run_id","start","status":"RUNNING"}`.

## Etsy (yalnız Claude in Chrome)
- Önce `operations/ETSY_LIVE_LOCK.json`: kilitli ve süresi dolmamışsa **bekleme yapma**; koşuyu `WAITING_LOCK` olarak kaydet, Etsy dışı adımları yap, bitir. Kilit al → commit + push → çalış → bırak → commit + push.
- `policies/ETSY_SPEED_RULES.md`: tek sekme, istekler arası ≥20 sn, oturumda ≤30 düzenleme / ≤60 sayfa. CAPTCHA / 429 / "unusual activity" → DUR, `KIRMIZI:` rapor, tekrar deneme yok.
- Chrome bağlı değilse veya Etsy oturumu kapalıysa: Etsy adımlarını atla, `BLOCKED_NO_ETSY` kaydet.

## Kesin yasaklar (zamanlı koşularda istisnasız)
- Müşteriye mesaj **göndermek**, kupon/indirim/kampanya **oluşturmak veya değiştirmek**, ilan **yayınlamak**, canlı ilanda başlık/tag/açıklama/fiyat/varyant **değiştirmek**, Sheet'e yazmak, Drive'da değişiklik. Bunlar yalnız taslak + `approvals/APPROVAL_QUEUE.md` kaydı olarak hazırlanır; Samet sohbette onaylar.
- İstisnalar: ZIP-TASK-15 (D-052) aktif ilanlarda yalnız başlık + 13 etiketi `seo_refresh.py` ile günde ≤10 ilan günceller; zip-review-request (D-049) onaylı metinle yalnız 2 siparişe yorum isteği gönderir. ZIP-TASK-01 Etsy **Draft** oluşturur/kaydeder (yayınlamaz — yayını Samet elle yapar, D-021). Etsy'de Active olduğu doğrulanan ürünün Sheet satırları sarıya boyanır (D-020).
- Müşteri kişisel verisi (ad, adres, sipariş no, mesaj metni) yalnız `private/` (git'e girmez) altına yazılır; ortak dosyalara yalnız anonim kimlik (C-xxxx) ve sayılar.
- Uydurma metrik/ölçü/durum yok; veri yoksa "VERİ YOK".

## Bitiş
1. Raporu `reports/daily/<YYYY-MM-DD>/<TASK>.md` olarak yaz; `reports/daily/<YYYY-MM-DD>/DASHBOARD.md` içindeki kendi bölümünü güncelle (yoksa oluştur).
2. Öğrendiklerini `memory/AGENCY_LEARNING_LOG.md`'ye 1–3 satır, hataları `memory/ERROR_LOG.md`'ye ekle; geliştirme fikirlerini `memory/IMPROVEMENT_BACKLOG.md`'ye.
3. `logs/runs/<TASK>.jsonl`: `status` = DONE / PARTIAL / BLOCKED_* / FAILED, `end` zamanı.
4. `git add -A && git commit -m "<TASK> <tarih>" && git push` (Co-Authored-By satırıyla). Push başarısızsa raporda belirt.
5. Son mesaj: CLAUDE.md §8 formatı, Türkçe; kritik sorun varsa ilk satır `KIRMIZI:`.
