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
- Uygulama durumu: UYGULANDI (2026-12-10) — https://github.com/zipsilveretsy-netizen/zip-jewelry-agency (private), dal `main`. Medya dosyaları .gitignore ile depoya girmez (Drive kaynaktır).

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

### D-009 — Aktif görsel standardı: V4 (Claude tasarımı)
- Tarih: 2026-12-10 · Kararı veren: Samet ("sen daha iyisini yapabilirsin, sistem böyle daha iyi") · Departman: ZIP-03, ZIP-05
- Önceki kural: V3 (11) / V2 (12) seçimi açık (Q-03)
- Yeni kural: `brand/visual/VISUAL_STANDARD_V4.md` aktif. 12 slot + 8'e kadar ek gerçek foto + video. 01 HERO kompozit, 02 web stüdyo, 03 düzenlenmemiş gerçek foto (zorunlu), her slotta kaynak öncelik sırası ve yedek. V3/V2 referans olarak saklanır.
- Neden: Samet yetki verdi; V3 eksik fotoğrafta tıkanıyordu, V2 Etsy kuralını slotla garanti etmiyordu.
- Uygulama durumu: UYGULANDI

### D-010 — Listeleme standardı: Master Prompt §8 → `templates/LISTING_PROMPT.md`
- Tarih: 2026-12-10 · Kararı veren: Samet (ayrı ChatGPT promptu yerine master promptu iletti) · Departman: ZIP-04
- Önceki kural: ZIP-04, ChatGPT "Etsy Listeleme Şablonu" promptu gelene kadar içerik üretmez (Q-02)
- Yeni kural: Listeleme içeriğini Claude, `templates/LISTING_PROMPT.md` standardıyla doğrudan yazar; ChatGPT isteğe bağlı. `[ONAY]` işaretli sabit metinler (iade politikası, altın kaplama tanımı, beden tablosu) doğrulanınca kilitlenir (Q-28).
- Uygulama durumu: UYGULANDI

### D-011 — Etsy görsel kaynakları: web sitesi + Drive ham + video + mockup
- Tarih: 2026-12-10 · Kararı veren: Samet · Departman: ZIP-02, ZIP-03
- Önceki kural: Web görselleri doğrulanana kadar UNVERIFIED, gerçek foto sayılmaz (Q-23)
- Yeni kural: Web sitesi görselleri, Drive ham görselleri, gerçek video ve mockup görselleri Etsy ilanına eklenir. Web görselleri `WEBSITE_IMAGE` türüyle kullanılır (Etsy'nin "düzenlenmemiş gerçek foto" şartını yalnız Drive ham fotoğrafı karşılar).
- Uygulama durumu: UYGULANDI (V4 slot 02, 03, 13–20)

### D-012 — Eksik fotoğraf/video: prompt ile üretim (bariyerli)
- Tarih: 2026-12-10 · Kararı veren: Samet ("video ya da ham görsel olmayanlarda prompt ile üretip ekleyelim") · Departman: ZIP-03, ZIP-05
- Önceki kural: ZIP-03 prompt §5/§11 — eksik açı YZ ile üretilmez, firma sahibinden istenir
- Yeni kural: Eksik açı (el, yan profil, lifestyle) referans tabanlı AI_MOCKUP ile üretilebilir; eksik video önce gerçek fotolardan PHOTO_MOTION ile, gerekirse ürün bazında onaylı AI_VIDEO ile.
- Çelişki çözümü: Son tarihli karar geçerli; ZIP-03 Design Lock'un özü korunur — en fazla 3 AI_MOCKUP, 01/03/05/kartlarda yasak, referansla yan yana QC (V48–V54), sapma = RED, beyan satırı.
- Uygulama durumu: UYGULANDI (`AI_MOCKUP_PROMPTS.md`, `photo_motion_video.py`, `video_prepare.py`)

### D-013 — Sıra: önce sistem, sonra deneme, sonra günlük görevler
- Tarih: 2026-12-10 · Kararı veren: Samet · Departman: ZIP-00
- Yeni kural: Valkyrie zorunlu pilot değil; verileri saklanır. Önce sistem tamamlanır → deneme ürünü → günlük/zamanlı görevler. Samet'in mevcut iş akışı (master §7) temel alınıp geliştirilir.
- Uygulama durumu: UYGULANDI (ROADMAP güncellendi)

### D-014 — Altın kaplama tanımı, ölçü rehberleri ve bilgi kartı stili
- Tarih: 2026-12-10 · Kararı veren: Samet · Departman: ZIP-03, ZIP-04
- Önceki kural: Q-28(b)(c) ve Q-25 açık; kart stili taslak
- Yeni kural:
  1. Micro Gold Plated = 925 gümüş üzerine mikro altın kaplama → İngilizce: "micro gold plating over 925 sterling silver".
  2. Yüzük ölçüleri TR 9–36 (Etsy varyant ölçüleri), US karşılıkları Samet'in onaylı kartındaki tablodan → `brand/SIZE_GUIDES.json`. Kolye zincir boyları 40/45/50/55/60 cm (inç karşılığı hesaplandı).
  3. Bilgi kartı stili Samet'in mevcut kartlarından alındı (`brand/visual/reference/`): koyu zemin, krem serif başlık, altın ince çizgi ve alt başlık, ince altın çerçeve. `info_card.py` bu stille üretir.
- Uygulama durumu: UYGULANDI. Font bağlantıları mesajda gelmedi; referans kartlar DejaVu Serif/Sans ile birebir uyumlu (Q-25 kısmen).

### D-015 — Bileklik ölçüleri, zincir tipleri, kart stili kilidi, deneme zamanı
- Tarih: 2026-12-10 · Kararı veren: Samet · Departman: ZIP-03, ZIP-04, ZIP-00
- Yeni kural:
  1. Bileklik boyları 18/19/20/21/22/23 cm; her boya +1 cm ekleme yapılabilir ("+1 cm extra length available on request"). → `brand/SIZE_GUIDES.json`, `info_card.py bracelet_size`.
  2. Zincir tipleri DOC CABLE CHAIN (Classic rounded links) ve WHEAT CHAIN (Refined woven texture) **tüm kolye ve madalyonlarda** sunulur.
  3. Kart stili referans görsellerdeki gibi kalır; mevcut fontlar (DejaVu Serif/Sans) kalıcı. 4 örnek kart onaylandı.
  4. Deneme ürünü Claude in Chrome kurulduktan sonra yapılır.
- Uygulama durumu: UYGULANDI. Açık: +1 cm Etsy'de varyant mı kişiselleştirme notu mu (Q-31, Chrome ile şablon ilandan okunacak).

### D-016 — Zincir fotoğraf kaynağı ve "+1 cm" gösterimi
- Tarih: 2026-12-10 · Kararı veren: Samet · Departman: ZIP-03, ZIP-04
- Yeni kural: (1) CHOOSE YOUR CHAIN kartı zincir görselleri web sitesindeki DOC / Tilki Kuyruğu fotoğrafından (`brand/visual/reference/CHAIN_TYPES_SOURCE.webp`, 940 px; kart şeritleri ≤1,5× büyütme). (2) Bileklik ekstra boyu müşteriye "+1 cm" olarak gösterilir (D-015 metni güncellendi).
- Uygulama durumu: UYGULANDI (`info_card.py choose_chain`, `bracelet_size`). Not: Türkçe "Tilki Kuyruğu" İngilizcede genellikle "Foxtail Chain"dır; kartta onaylı "Wheat Chain" adı korunuyor → Q-33.

### D-017 — Zincir adı: Foxtail Chain
- Tarih: 2026-12-10 · Kararı veren: Samet · Departman: ZIP-03, ZIP-04
- Önceki kural: "Wheat Chain" (eski kart adı)
- Yeni kural: Tilki Kuyruğu zincir İngilizcede **Foxtail Chain** olarak yazılır (kart, ilan metni, etiketler). Mevcut canlı ilanlardaki adlar Samet onayı olmadan değiştirilmez.
- Uygulama durumu: UYGULANDI
