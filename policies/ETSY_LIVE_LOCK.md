# ETSY_LIVE_LOCK — Etsy canlı işlem kilidi

Amaç: Etsy üzerinde aynı anda yalnızca **bir** operatör (insan veya ajan) işlem yapar.

## Neden yerel kilit yetmez
Ekip farklı bilgisayarlarda çalışabilir; yerel dosya kilidi diğer makinelerden görünmez. Bu yüzden kilit **paylaşılan git deposundaki** `operations/ETSY_LIVE_LOCK.json` dosyasıdır ve alınması bir **commit + push** işlemidir. Push reddedilirse (başkası önce aldı) kilit alınmamış sayılır.

## Kilit alma
```
python3 automation/scripts/task_lock.py etsy-lock --owner "<isim>" --reason "<ürün/işlem>"
git add operations/ETSY_LIVE_LOCK.json && git commit -m "lock: etsy <isim>" && git push
```
- Push başarısız → `git pull`, kilit sahibine bak, BEKLE.
- Kilit en fazla 2 saat geçerlidir. 2 saatten yeni başka bir kilit varsa yalnız oku ve raporla.
- 2 saatten eski kilit = yarım kalmış koşu: içeriğini `logs/ETSY_OPS_LOG.md`'ye "yarım kalan kilit" olarak yaz, kilidi sil, işe başlamadan önce yarım kalan işin Etsy'deki durumunu kontrol et (çift taslak yaratma).
- Hız kuralları: `policies/ETSY_SPEED_RULES.md`.

## Kilit bırakma
`python3 automation/scripts/task_lock.py etsy-unlock --owner "<isim>"` → commit + push.

## Tek operasyon kuyruğu
Canlı Etsy işlemleri yalnızca `operations/TASK_QUEUE.json` içinde `etsy_live: true` ve onay ID'si (`approval_id`) olan işler üzerinden yürür. Kuyrukta olmayan canlı işlem yapılmaz.

## Durdurma koşulları
CAPTCHA · HTTP 429 · "unusual activity" · giriş istemi · beklenmeyen sayfa → işlemi bırak, kilidi koru, Samet'e `KIRMIZI:` rapor, tekrar deneme yok.

## Erişim yöntemi
Platformun izin verdiği yöntemler: Etsy Open API v3 (resmî uygulama anahtarı) veya yetkili kullanıcının kendi giriş yaptığı tarayıcı (Claude in Chrome). Gizli uç noktalar, kısıt aşma, otomatik giriş YASAK.
