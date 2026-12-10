# DECISIONS — Karar kaydı

Kurallar: Sadece Samet'in onayladığı kararlar girer. Eski karar silinmez; geçersiz olan `GEÇERSİZ (yerine D-xxx)` olarak işaretlenir. Çakışmada en son tarihli onaylı karar geçerlidir. Öneriler burada değil `memory/OPEN_QUESTIONS.md` içindedir.

Şablon:
```
### D-XXX — <başlık>
- Tarih:
- Kararı veren:
- Departman:
- Önceki kural:
- Yeni kural:
- Neden:
- Uygulama durumu: UYGULANDI / BEKLİYOR / GEÇERSİZ
```

### D-001 — Master System Prompt V1.0 başlangıç anayasasıdır
- Tarih: 2026-12-10
- Kararı veren: Samet
- Departman: ZIP-00 (tümü)
- Önceki kural: —
- Yeni kural: Master prompt V1.0 içindeki bütün kurallar yürürlüktedir (CLAUDE.md özetler).
- Neden: Ajans kurulumu.
- Uygulama durumu: UYGULANDI

### D-002 — İlk kurulum salt okuma modundadır
- Tarih: 2026-12-10
- Kararı veren: Samet (master prompt §27)
- Departman: Tümü
- Yeni kural: Etsy canlı işlem yok, Sheets'e yazma yok, Drive'da taşıma/silme yok, zamanlı görev etkinleştirme yok. Pilot: salt okuma + yerel taslak + kalite kontrol.
- Uygulama durumu: UYGULANDI

### D-003 — Etsy satış fiyatı = Sheet Y × 2, yuvarlama yok
- Tarih: 2026-12-10
- Kararı veren: Samet
- Departman: ZIP-07, ZIP-06, ZIP-05
- Önceki kural: Y'nin nasıl kullanılacağı belirsizdi (Q-06).
- Yeni kural: Her varyant için Etsy fiyatı = o varyantın Y (Önerilen Satış Fiyatı $) değeri × 2. Yuvarlama yapılmaz (örn. 205.99 → 411.98). Eşleştirme H (Varyant) sütununa göre.
- Neden: Samet kararı.
- Uygulama durumu: UYGULANDI (price_match.py, PRODUCT_REGISTRY price_etsy_usd)
- Not: Y değeri Sheet'te değişirse Etsy fiyatı yeniden hesaplanır; mevcut canlı ilanların fiyatları bu karar nedeniyle değiştirilmez (ayrı onay).

### D-004 — Etsy erişimi Claude in Chrome ile
- Tarih: 2026-12-10
- Kararı veren: Samet
- Departman: ZIP-06 (ve Etsy'ye dokunan tüm departmanlar)
- Yeni kural: Etsy Shop Manager işlemleri, Samet'in kendi giriş yaptığı Chrome'daki Claude in Chrome eklentisiyle yapılır. Şifreyi Claude girmez. Etsy API kullanılmaz (şimdilik).
- Uygulama durumu: BEKLİYOR — eklenti bu bulut oturumuna bağlı değil (bkz. TOOLS_AND_ACCESS).

### D-005 — Kalıcılık: ücretsiz özel GitHub deposu
- Tarih: 2026-12-10
- Kararı veren: Samet
- Yeni kural: Ajans klasörü ücretsiz özel bir GitHub deposunda tutulur; ekip senkronu ve kilitler bu depo üzerinden.
- Uygulama durumu: BEKLİYOR — oturumun GitHub bağlantısı geçersiz, depo henüz oluşturulamadı.

### D-006 — PlushNestCraft referans paketinden alınan operasyon kuralları
- Tarih: 2026-12-10
- Kararı veren: Samet (master prompt §27.1: referans PDF incelenip uygun mantık taşınacak)
- Yeni kural: `policies/ETSY_SPEED_RULES.md` (hız/kısıt kuralları), ETSY_LIVE_LOCK 2 saat bayat kilit kuralı, JSON güvenli yazma (.bak + .tmp + mv), taslak doğrulama ve şablon kopyası temizlik dersleri yürürlüğe girer. Dijital ürüne özgü kurallar (PDF, DMC, Pattern Keeper, kanaviçe, 5 dil kitap, hediye mesajları) TAŞINMADI.
- Uygulama durumu: UYGULANDI

### D-007 — ZIP-03 Creative & Visual Production Master Prompt V1.0 kalıcı departman talimatıdır
- Tarih: 2026-12-10
- Kararı veren: Samet
- Departman: ZIP-03 (ZIP-04, ZIP-05, ZIP-06 ile ilişkili)
- Önceki kural: templates/VISUAL_SYSTEM.md (bekleyen yer tutucu)
- Yeni kural: `brand/prompts/ZIP-03_VISUAL_MASTER_PROMPT_V1.0.md` tam metni yürürlükte; modüler dosyalar: policies/DESIGN_LOCK.md, brand/visual/*, quality-control/VISUAL_QC_CHECKLIST.md, templates/VISUAL_MANIFEST.json, automation/scripts/visual/*.
- Uygulama durumu: UYGULANDI. Açık: aktif sistem V3 mü V2 mi (Q-03) — prompt da Samet'e sorulmasını şart koşuyor.
- Uyum notları: (1) Etsy resmî kuralına göre ilk görselin düzenlenmemiş foto olması gerekmez; en az bir düzenlenmemiş gerçek foto şart → V3'te 02 ON HAND (hiç düzenlenmeden) bu rolü üstlenir. (2) Ürün klasöründe görsel çalışma alanı `VISUAL_PRODUCTION/`; ham kaynak tek kopya ürün kökünde.

### D-008 — Master System Prompt V1.0 tam metni arşivlendi
- Tarih: 2026-12-10 · Kararı veren: Samet (yeniden iletti)
- Yeni kural: `brand/prompts/MASTER_SYSTEM_PROMPT_V1.0.md` anayasanın birebir metnidir; CLAUDE.md özetidir. Çelişkide: son tarihli DECISIONS > master prompt > CLAUDE.md özeti.
- Uygulama durumu: UYGULANDI
