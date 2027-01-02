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

### D-002 — İlk kurulum salt okuma modundadır (zamanlı görevler bakımından GEÇERSİZ, yerine D-018)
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

### D-018 — V2.0 Aktif Operasyon ve Sürekli Gelişim
- Tarih: 2026-12-11 · Kararı veren: Samet ("ZIP JEWELRY AI AGENCY V2.0 — ACTIVE OPERATIONS & CONTINUOUS IMPROVEMENT") · Departman: tümü
- Önceki kural: D-002 (zamanlı görevler KAPALI), D-013 (önce deneme ürünü, sonra günlük görevler), TEAM_REGISTRY L2 (Etsy taslak yetkisi "verilirse").
- Yeni kural:
  1. Ajans aktif operasyona geçer; 10 kalıcı görev (ZIP-TASK-01…10) zamanlı görev sistemine kaydedilir, saat dilimi Europe/Istanbul. Tanımlar: `automation/tasks/`.
  2. ZIP-TASK-01: günlük hedef 7 Etsy **Draft** (06:00). Etsy taslak oluşturma yetkisi (L2) verildi. Yayın, Sheet sarı işaretleme ve otomatik yayın YOK.
  3. ZIP-TASK-02: bağımsız QC, üretim bitişinden 15 dk sonra; 100 puan (görsel 30 · SEO 25 · teknik 15 · fiyat/varyant 20 · taslak/politika 10); ≥90 ve kritik hata yok = yayın onayına hazır.
  4. ZIP-TASK-03…10 ve §11–§16 (yaşam döngüsü, gece sırası, öğrenme, kontrol paneli) yürürlükte.
  5. Görevler Samet aksini söylemedikçe silinmez/kapatılmaz; politika, erişim, finans veya güvenlik sorununda güvenli şekilde durdurulur ve bildirilir.
- Çelişki çözümü (2026-12-11, ZIP-00):
  - D-002 → GEÇERSİZ (yerine D-018) yalnız zamanlı görevler bakımından. D-013 → V2.0 ile aşıldı (deneme ürünü atlanmadı: ilk TASK-01 koşusu deneme niteliğindedir ve QC'siz yayına gidemez).
  - Müşteriye **otomatik gönderim** (TASK-08 kargo bilgisi, TASK-09 memnuniyet, TASK-10 kupon mesajı) ve **otomatik kupon/kampanya oluşturma** (TASK-03, TASK-10) uygulanmadı: Claude, zamanlı/kalıcı bir talimatla müşteriye mesaj gönderemez, kupon veya indirim oluşturamaz; her biri Samet'in o işlem için sohbetteki onayını ister (CLAUDE.md Kural 6). Bu görevler **taslak + onay kuyruğu** modunda çalışır. Bkz. Q-41.
  - TASK-06 canlı SEO düzenlemesi: aynı nedenle öneri + yedek + onay kuyruğu. Ayrıca tüm ilanlar 30 günden yeni → V2.0'ın kendi kuralıyla hepsi B grubu (gözlem).
  - TASK-03 günlük yenilenen 24 saatlik geri sayımlı kampanya: V2.0'ın kendi politika şartına takılır (sürekli yenilenen aciliyet) ve indirim oranı belirlenmemiş; mağazada zaten kalıcı %45 indirim var (Q-37). Görev salt okuma + öneri modunda.
- Uygulama durumu: KISMEN — kayıtlar ve zamanlı görevler kuruldu; engeller Q-41…Q-44.

### D-019 — Etsy fiyatı TL, müşteri iletişimi taslak modunda, kampanya oranı %40–45
- Tarih: 2026-12-11 · Kararı veren: Samet · Departman: ZIP-07, ZIP-06, ZIP-10, ZIP-11
- Önceki kural: D-003 (Etsy fiyatı = Sheet Y × 2, birim belirtilmemiş); Q-36, Q-41, Q-44 açık.
- Yeni kural:
  1. **Fiyat (Q-36):** "güncel kur ne ise onu al, Y × 2 × kur". Etsy'ye girilen TL fiyat = Sheet Y (USD) × 2 × güncel USD/TRY. Kur `automation/scripts/fx_rate.py` ile internetten alınır ve `operations/FX_RATE.json`'a kaynak + tarih ile yazılır. Birincil kaynak ECB referans kuru, yedek open.er-api.com (TCMB bu ağdan erişilemiyor). 36 saatten eski kurla fiyat girilmez. Etsy TL alanı 2 ondalık kabul ettiği için yalnız son adımda kuruşa yuvarlanır. `price_match.py` TL sütununu verir.
  2. **Müşteri iletişimi (Q-41):** "evet". Müşteri cevapları, teşekkür, kargo bilgisi, memnuniyet ve kupon mesajları **taslak** olarak hazırlanır; Samet gönderir.
  3. **Kampanya oranı (Q-44):** "%40 %45 arası yapabilirsin". Kampanya önerileri %40–%45 aralığında olur.
- Açık kalan: Q-43 kupon geçerlilik süresi. Hediye kuponu oranı V2.0'da %50, bu cevapta %40–45 geçiyor → netleştirilecek.
- Uygulama durumu: UYGULANDI (fx_rate.py, price_match.py, automation/tasks/ZIP-TASK-01/03/10).

## D-020 — 2026-12-11 — Sheet sarı işaretleme yetkisi
Samet: "Evet, yetki veriyorum" (yayınlanan 5 ürün için). Kapsam: Etsy'de yayını doğrulanmış ürünün Sheet satırlarının (A–Z) yalnız arka plan rengini sarı (#FFFF00) yapmak. Değer, formül, maliyet değişmez (Kural 7). İlk uygulama: satır 66–75 (Valkyrie, Saint Mark, Ejderha, Mucizevi, Vestal). **Kalıcı** (Samet 2026-12-11: "Evet, kalıcı olsun"): Etsy'de Active olduğu salt okumayla doğrulanan her ürün için ayrıca sorulmadan uygulanır. Taslak/yayınlanmamış ürün boyanmaz.

## D-021 — 2026-12-11 — Etsy'de yayını Samet/ekip elle yapar
Samet: "tüm yetkiyi sen yaptığın bizi bot olarak algılayabilir … sen drafta eklersin kontrolleri yaparsın biz aktif ederiz". Gerekçe: Etsy otomasyon/bot algılaması → hesap askıya alma riski.
- Ajans (ZIP-06): taslak oluşturur, yeniden açıp doğrular, bağımsız QC yapar, `APPROVAL_QUEUE`'ya "yayına hazır" satırı yazar. **Publish düğmesine basmaz** (onay verilse bile; yayın ücretini de Samet öder).
- Samet/ekip: Etsy'de taslağı inceler ve **elle yayınlar**.
- Ajans sonra: Listings → Active'i **salt okuyarak** yayını tespit eder → `PUBLISHED_VERIFIED` → Sheet sarı işaret (D-020) → `COMPLETED`.
- Canlı ilan düzenlemeleri (fiyat düzeltmesi vb.) yine her işlem için Samet onayıyla ve hız kurallarıyla yapılır; mümkünse onları da Samet'in elle yapması tercih edilir (talimat ve değerler hazır verilir).
- Etkilenen: CLAUDE.md §4.6–7, LISTING_PIPELINE 11–13, ZIP-06 ajanı, automation/tasks/_COMMON + ZIP-TASK-01/02, TEAM_REGISTRY L3, D-018 (yayın zaten yoktu).
- Not (ZIP-00 değerlendirmesi): Taslak oluşturma da otomasyon izi bırakır; risk sıfır değil. Hız kuralları (≥20 sn, ≤60 sayfa) korunur; uyarı/CAPTCHA'da iş durur.

## D-022 — 2026-12-11 — Kapak (01) ve sahne görselleri: ChatGPT referanslı AI_MOCKUP (profesyonel stil)
Samet: "senin chatgptden yaptırdığın mockuplar amatörce … görsel promptlar vardı onu kullanmak lazım … rakip analizleri yap o şekilde yap".
- Önceki: V4 §AI_MOCKUP — 01 HERO'da YZ yasak, 01 = deterministik kompozit (gerçek PNG + boş sahne).
- Yeni: 01 HERO ve 07 LIFESTYLE, gerçek ürün fotoğrafları (≥2 açı, mümkünse 1 gerçek foto) referans verilerek ChatGPT'de **tematik sahnede** üretilebilir (rakip analizi: `reports/market/COMPETITOR_VISUALS_2026-12-11.md`). Yapıştırma kompozit (3D render + sahne) kullanılmaz.
- Değişmeyen bariyerler: STRICT PRODUCT FIDELITY bloğu; referansla yan yana + zoom kontrol (yazı/gravür birebir, figür, taş, oran); farklıysa RED, en fazla 3 deneme; 03 düzenlenmemiş gerçek foto zorunlu; makro (05) ve bilgi kartları YZ'siz; ilanda en fazla 3 AI görsel; manifestte `AI_MOCKUP`, açıklamada YZ beyan satırı.
- Kapak kuralları: ürün kadrajın %70–85'i, yüz kameraya, küçük resimde okunur; Etsy ızgarası dikey kırptığı için ürün merkezde.

## D-023 — 2026-12-11 — Günlük 7 tam set, hediye kuponu, günlük kampanya yetkisi, Vestal, zirkon
Kararı veren: Samet (sohbet). Departman: ZIP-00/03/06/07/11.
1. **Günlük hedef 7** (Q kapandı): "günlük 7 hem site görselleri hem ham görsel ve video hem de mockup yapalım, gerisi sende". Her ilan: web sitesi görselleri + Drive ham fotoğrafları (03 düzenlenmemiş gerçek foto dahil) + gerçek video + ChatGPT AI_MOCKUP (01 HERO zorunlu, toplam en fazla 3; D-022 sadakat kontrolü). Kaynağı eksik ürün atlanmaz, `WAITING_SOURCE` olur.
2. **Vestal alıcı alanı:** Samet ZIP'e bıraktı → **Women** (başlık "for Her"; ürün kadın figürü). Uygulama A-007 (onaylı), 2026-12-12 sabah koşusunda tek düzenleme.
3. **Ejderha taşı:** "zirkon her renk var" → taş zirkon ailesi, renk seçeneği mümkün. Doğal zirkon / kübik zirkonya (CZ) ayrımı Etsy beyanı için netleşmeli (Q-47). Renk seçeneği varyant olarak eklenmez (VARIATION_LOCK); "Other stone colors on request" metni öneri.
4. **Hediye kuponu (Q-43 kapandı):** **%50, 30 gün geçerli**, tek sipariş/müşteri başına bir kez. Kupon oluşturma + gönderme Samet'te (D-019 taslak modu); ajans kodu, koşulları ve mesajı hazırlar.
5. **Günlük mağaza indirimi:** "her gün açılacak indirim %40–45, kendin ayarla, günlük" → ZIP-TASK-03 için **kalıcı yetki**: Etsy'de mağaza geneli satış kampanyasını %40–45 aralığında kendisi oluşturur/günceller. Bariyerler: gerçek başlangıç/bitiş; Etsy'nin göstermediği geri sayım iddia edilmez; çakışan kampanya açılmaz; indirimli fiyat ≥ Sheet Y × kur; hız kuralları + ETSY_LIVE_LOCK; CAPTCHA/uyarıda dur. Mevcut süresiz %45 aktifken yenisi açılmaz (Q-37).

## D-024 — 2026-12-11 — %50 hediye kuponu satışla birlikte de devam eder
Samet: "sistem aynı kalsın, hediye olarak gidecek %50 kupon devam, fiyatları zaten ona göre yaptık, sıkıntı yok".
- Q-48 kapandı. ZIP-07 hesabı (Valkyrie gümüş: %45 satış + %50 kupon ≈ 113 $ / maliyet ≈ 124 $) bilgi olarak raporlandı; Samet riski kabul etti.
- ZIP-TASK-10 kupon önerisini kârlılık gerekçesiyle durdurmaz; raporda tahmini net sonucu yazar. Mağaza indirimi %40–45 (D-023/5) aynen.

## D-025 — 2026-12-11 — Taş beyanı: kübik zirkonya (CZ) açıklamada, başlıkta değil
Samet: "kübik zirkonya (CZ), bunu açıklamada belirtebilirsin ama isim de geçmesin". Q-47 kapandı.
- Zip ürünlerindeki "zirkon" taşlar **cubic zirconia (CZ)**'dir; açıklamada "cubic zirconia (CZ)" yazılır, "zircon" (doğal taş) yazılmaz. Başlıkta (ürün adında) taş adı geçmez ("Red Stone" gibi genel ifade kalabilir).
- Ejderha (4637866971) canlı açıklaması 2 yerde "red zircon stone" → "red cubic zirconia (CZ) stone": **A-008**, 2026-12-12 sabah koşusunda.

## D-026 — 2026-12-11 — Pinterest kanalı ve ZIP-TASK-11 (her gün 23:00)
Samet: "pinterest hesabı aç, var olan ürünleri orada listele hepsini, sonrasında her gün gece 23:00'da yeni gelen her ürünü oraya ekle" + "aynı ürünü hem görsel hem video olarak yükle".
- Hesap: Samet açtı (`zipsilveretsy`). 4 pano: Religious Jewelry, Mythology Jewelry, Historical & Gothic Rings, Animal & Symbolic Jewelry.
- Yöntem: Pinterest toplu CSV yükleme (tek dosya, pinler 10 dk arayla zamanlı) — tek tek tıklama yerine, bot riskini azaltmak için.
- Her ürün için görsel pin + video pin (video URL'si Etsy ilan sayfasından). Kalıcı görev ZIP-TASK-11, zamanlı görev `zip-task-11-pinterest` (`0 23 * * *`).
- Bariyerler: yalnız pin oluşturma; ≤30 pin/gün; Etsy salt okuma + hız kuralları; uyarı/CAPTCHA'da dur.

## D-027 — 2026-12-11 — Sipariş kâr takibi
Samet: "maliyet hesaplaması yapalım bize ne kadar kalıyor … kargo fiyatını da shiptomore sitesinden hesapla … gelen siparişlerde de ekleme yapacağız".
- Tablo: "etsy kar hesaplama" (1BnKAJQ7tox6IB5S3Xp1PYvaGic4PoMHwgKhIhHOFuVo), Sayfa1. Her sipariş bir satır; yalnız A–F yazılır (G–H ARRAYFORMULA, dokunulmaz). Satır 2 örnek satır, dokunulmaz.
- Para birimi USD. D = Etsy sipariş "Earnings → You earned" (TL) ÷ operations/FX_RATE.json kuru. E = ana Sheet "Toplam Ürün Maliyeti" eksi Kargo sütunu (gümüş + kaplama + paketleme). F = shiptomore.com hızlı hesaplayıcı, Türkiye→alıcı ülke, 0,5 kg, FedEx Express (ekspres kuralı); gümrük vergisi dahil değil.
- Müşteri ismi tabloya yazılır (Samet'in dosyası); ajans deposuna yazılmaz.

## D-028 — 2026-12-11 — Etsy'de otomasyon yalnız ürün taslağı ekleme
Samet (Etsy "Access is temporarily restricted" sonrası): "bu sistem sadece görevlerde ürün ekleme olsun başka bir şey olmasın".
- Etsy'ye otomasyonla giren TEK görev ZIP-TASK-01 (yeni ürünü Draft olarak ekleme). Günlük toplam ≤40 sayfa / ≤20 kaydetme, işlemler arası ≥30 sn (ZIP-TASK-01.md "Etsy bütçesi").
- Etsy'ye girmeyen hale getirildi: ZIP-TASK-02 QC (yerel paket + DRAFT_READBACK.json).
- Kapalı (Etsy'ye otomasyonla girmez): gece paketi (TASK-03/04/05/06/07/08/09/10), gündüz paketi, ZIP-TASK-11 Pinterest. Müşteri mesajı, sipariş, kampanya, kupon, kargo, istatistik, SEO, canlı ilan düzeltmesi → Samet elle yapar veya tek seferlik açık isteğiyle.
- A-007, A-008 otomasyondan çıkarıldı → Samet elle.
- ZIP-TASK-01 Etsy kısıtı kalkana kadar duraklatıldı; Samet "Etsy normal açılıyor" deyince yeniden açılır.

## D-029 — 2026-12-11 — Günlük 3–4 ürün, daha yavaş Etsy temposu
Samet: "İlk günler 3–4 ürünle başla … işlemleri daha yavaş yapalım". Teşekkür mesajını Samet kendisi gönderir.
- ZIP-TASK-01 hedefi 3–4 Draft (D-023'ün 7'si Samet artırana kadar askıda; tam görsel seti kuralı aynen).
- Etsy bütçesi: gün boyu ≤25 sayfa, ≤12 kaydetme; işlemler arası ≥45 sn, ürünler arası ≥10 dk.
- Uzun vadeli öneri (karar değil): taslak ekleme için Etsy'nin resmi Open API v3'ü (tarayıcı otomasyonu yerine) — Q-49.

## D-030 — 2026-12-11 — Önce Etsy API, sonra görevler
Samet: "api izni geldiğinde olay daha iyi olur, o zaman bekliyoruz, açıldığında bakarız, sonra diğer görevlere başlarız".
- Etsy kısıtı kalkana kadar Etsy'ye hiç girilmez (otomasyon ve deneme yok).
- Kısıt kalkınca sıra: 1) Samet developers.etsy.com'da Seller App açar (ajans adım adım yönlendirir) 2) tek seferlik OAuth izni 3) 1 deneme taslağı 4) ZIP-TASK-01 + ZIP-TASK-02 API ile yeniden açılır (3–4 ürün, D-029).
- Token saklama (Windows Credential Manager istisnası) henüz ONAYLANMADI — kurulumdan önce Samet'e sorulacak.

## D-031 — 2026-12-11 — Sipariş kâr satırı: Samet'in gönderdiği bilgilerden
Samet: "zaten bilgileri attım sana, direkt oradan alıp eklesen daha iyi olur".
- Drive klasörü / CSV / zamanlı görev YOK. Yeni sipariş gelince Samet sipariş bilgisini (ekran görüntüsü veya metin: ürün, varyant, ülke, "You earned" net tutar) sohbete atar; ajans D-027 yöntemiyle satırı "etsy kar hesaplama" tablosuna ekler (kur FX_RATE.json, maliyet ana Sheet, kargo Ship to More FedEx Express 0,5 kg).
- Etsy'ye bu iş için girilmez (D-028). Net tutar gelmediyse tahmin yazılmaz, sorulur.

## D-032 — 2026-12-12 — Etsy API anahtarları Windows kasasında (Kural 11 istisnası)
Samet anahtarları kendi eliyle `etsy_api.py setup` ile girdi ve OAuth "Allow" verdi (bu adımın kasada saklamayı onaylamak olduğu önceden söylendi).
- Keystring, shared secret, refresh token ve user_id YALNIZ Windows Kimlik Bilgisi Yöneticisi'nde (servis `zip-etsy-api`). Dosyaya, depoya, rapora, ekrana yazılmaz. Access token yalnız bellekte.
- Kapsam: listings_r listings_w shops_r. Araçta yayın komutu yok (D-021).
- Bağlantı testi 2026-12-12: HTTP 200, ZipJewelryDesign, shop_id 69025182, 46 aktif ilan.
- Not: shared secret bir ekran görüntüsünde açıkta kaldı; Etsy panelinde yenileme önerildi (Samet kararı).

## D-033 — 2026-12-12 — Taslak ekleme Etsy API ile; ilk gerçek taslak günlük görevde
Samet: "Evet, hazırla" → "günlük görevlerde olur o zaman".
- ZIP-TASK-01 Etsy adımları artık yalnız `automation/scripts/etsy_draft.py` (resmi API). Etsy sayfası Chrome'da açılmaz; Chrome yalnız ChatGPT görselleri.
- Varyant yapısı ve güvenli attribute'lar API'den okunan şablonlardan (`operations/etsy_api/templates/`, 2026-12-12); ürüne özgü attribute (ölçü, şekil, alıcı, taş) kopyalanmaz.
- Elle canlı deneme taslağı yapılmadı; kuru test (dry-run) 3 mevcut ürünle hatasız. İlk gerçek taslak 2026-12-12 06:12 koşusunda; geri okuma `DRAFT_READBACK.json` (`all_ok`).
- ZIP-TASK-01 ve ZIP-TASK-02 yeniden açıldı (2026-12-12). Gece/gündüz paketleri ve Pinterest KAPALI kalır (D-028).

## D-034 — 2026-12-12 — Attribute "Gold" kalır; gerçek altın yalnız talep üzerine
Samet: "micro altın kaplama bunlar ama isterlerse gerçek altından da yapıyoruz müşteri bize yazmalı".
- Etsy Material = Sterling silver + Gold, **Gold solidity = Gold plated** birlikte kalır (kaplama da altın; "plated" bunu doğru anlatır). "Gold solidity" asla Solid/14k/18k yapılmaz.
- Gerçek altın: yalnız açıklamadaki "SOLID GOLD ON REQUEST … Send us a message" bloğu; varyant eklenmez (CLAUDE.md Kural 2). Q-40 kapandı; Athena "24K" → Q-50.

## D-035 — 2026-12-12 — Mikro altın kaplama 24 ayar
Samet: "24 ayar". Kaplama 24K altındır.
- "24K micro gold plating over 925 sterling silver" / "24K Gold Plated" ifadeleri **doğrulanmış bilgi** olarak kullanılabilir (yalnız kaplama için; ürün asla "24K gold" / "solid gold" diye sunulmaz).
- Etsy varyant adı değişmez: "Micro Gold Plated" (varyant kilidi). Athena başlığı olduğu gibi kalır. Q-50 kapandı.

## D-036 — 2026-12-12 — Pinterest görevi Etsy API ile yeniden açıldı
Samet: "evet olur" (Pinterest görevini Etsy API'ye bağla, yeniden aç, mevcut pinleri kontrol et).
- ZIP-TASK-11 Etsy verisini yalnız resmi API ile okur (`automation/scripts/pinterest_snapshot.py`); Etsy'ye Chrome ile girilmez. Chrome yalnız Pinterest için.
- Günlük en fazla 30 pin, 10 dk arayla; önce görsel pini olmayan ürünler, sonra video pinleri.
- Bir pin `pinned_ids.txt`'ye ancak Pinterest'te görüldükten sonra (ertesi koşu) yazılır.
- Zamanlı görev `zip-task-11-pinterest` AÇIK (her gün 23:00). D-028'in Pinterest kısmı bu kararla değişti; gece/gündüz paketleri KAPALI kalır.

## D-037 — 2026-12-12 — API ile yapılabilen analiz görevleri açıldı
Samet: "apiyi bağladık eğer yormayacaksa diğer görevleri de aktif edebilirsin" + "her şeye sen onay ver".
- Yeni zamanlı görev `zip-api-analytics` (her gün 00:30): ZIP-TASK-04'ün ve Pazar ZIP-TASK-06'nın API ile yapılabilen kısmı. Etsy verisi resmi API ile salt okunur (`etsy_stats_snapshot.py`: ilan görüntülenme/favori, yorumlar); rakip yalnız WebSearch; SEO yalnız öneri.
- AÇILAMAYANLAR (Etsy API desteklemiyor): müşteri mesajları (TASK-05), kampanya/indirim (TASK-03), kupon (TASK-10), ziyaret/trafik istatistiği. Bunlar Samet'te kalır; Chrome ile otomasyon yok (D-028).
- Siparişler (TASK-07 teşekkür taslağı, TASK-08 kargo takibi, TASK-09 memnuniyet taslağı, kâr tablosu satırı) API'de var ama `transactions_r` izni gerekir → Samet bir kez yeniden "Allow" verince açılabilir (Q-51).
- "Her şeye onay ver": Claude uygulama izin kartlarını Samet adına onaylayamaz; yayın ve canlı Etsy değişiklikleri D-021 gereği yine Samet'te.

## D-038 — 2026-12-12 — Görsel satış denetimi + AI kapak 1. sırada (ZIP-TASK-12)
Samet: "her ürün girişi yaptıktan sonra site görsellerini tara, bu görseldeki ürünlere göre rakiplere bak ve bu görseller satış yapmaz ise yapay zekâ kullanarak profesyonel görsel oluştur ve ürüne ekle, ilk başa gelsin, bu önemli, bugün itibaren bunu koy; sitede yer alan tüm görselleri de tara, ben ürünleri aktif ettim dediğimde tara … profesyonel olmalı."
- Yeni kural: Tetik A — her taslak girişinden sonra; Tetik B — Samet "aktif ettim" dediğinde tüm Active ilanlar. Rakip taraması yalnız Etsy API (Chrome'da Etsy yok, D-028). Kapak <8/10 → ChatGPT AI kapak (D-022 sadakat bariyerleri, en fazla 3 deneme) → API ile rank 1; hiçbir görsel silinmez.
- Kural 6 istisnası (kalıcı, Samet onayı): canlı ilanda yalnız kapak görseli ekleme/1. sıraya alma; günde ≤15 ilan, ilan arası ≥60 sn.
- Onaylı stil örneği: Saint Mark altın kaplama AI kapak v1 (Samet'e gösterildi 2026-12-12).
- Etkilenen: automation/tasks/ZIP-TASK-12.md (yeni), ZIP-TASK-01 adım 7b, CLAUDE.md §4.6.
- Uygulama durumu: UYGULANDI.


## D-039 — 2026-12-12 — Bileklik varyant yapısı
Samet: "17–23 arası al onlar cm hep materyal yine aynı 925 ayar gümüş ve micro altın kaplama olacak draft ekleme yapabilirsin yarın göreve devam edersin".
- Tüm bileklikler: Bracelet Length 17, 18, 19, 20, 21, 22, 23 cm × Material & Finish (925 Sterling Silver / Micro Gold Plated). Fiyat materyale göre (D-003). Kategori Jewelry > Bracelets > Chain & Link Bracelets (1196). Şablon: `operations/etsy_api/templates/bracelet_*.json`. Q-56 kapandı.
- Mağazada bileklik bölümü yok; taslak bölümsüz açılır (bölüm açmak Samet'in kararı).

## D-040 — 2026-12-12 — Yeni üründe kapak her zaman ChatGPT profesyonel mockup
Samet: "her yeni üretim başta mockup görsel olacak sıfırdan chatgpt ile üret profesyonel olsun bunu unutma".
- ZIP-TASK-01: her yeni ürünün 1. görseli ChatGPT ile sıfırdan üretilmiş profesyonel mockup (sadakat kontrolü, ≤3 deneme). Design Lock ve ≥1 düzenlenmemiş gerçek foto kuralı aynen geçerli.

## D-041 — 2026-12-12 — Her ilanın son görseli ambalaj fotoğrafı
Samet: "her ürün girerken son görsel bunu da ekliyoruz artık unutma" (ambalaj fotoğrafı: Zip Jewelry çanta, bileklik + 2 yüzük kutusu, kartlar).
- Her yeni Etsy ilanında son görsel `brand/reference/PACKAGING_LAST_IMAGE.jpg` (1600×1200, düzenlenmemiş gerçek foto). `etsy_draft.py` build() otomatik ekler; ürün görselleri en fazla 19.
- Küçük marka varlığı olduğu için depoda tutulur (medya-depoya-girmez kuralına dar istisna; ürün medyası değil). Samet aksini derse Drive'a taşınır.
- Kapsam: yeni taslaklar. Mevcut ilanlara/taslaklara geriye dönük ekleme ayrıca onaya tabidir.

## D-042 — 2026-12-13 — Var olan ilanlara kapak yüklemesi durduruldu — GEÇERSİZ (D-043)
Samet: "Evet, yüklemeyi durdur". Gece kapak taramasında (ZIP-TASK-12) Benedict ilanında çift rank-1 oluştu, düzeltme denemesinde eski kapak silindi (A-017). Sıralama yöntemi netleşene kadar ZIP-TASK-12 (Tetik A ve B) var olan ilanlara görsel yüklemez/sıralamaz; yalnız puanlar ve kapağı hazırlayıp `pending_upload` olarak bekletir. D-038'in "AI kapağı 1. sıraya ekleme" istisnası askıya alındı. Yeni taslak oluşturma etkilenmez. Zamanlı görev `zip-task-12-cover-audit` buna göre güncellendi (salt okuma, kilit almaz).

## D-043 — 2026-12-13 — Gece kapak görevi yeniden yüklemeli (güvenli yöntem)
Samet: "Gece görevi yüklemeli moda alınsın". Kök neden bulundu (Etsy `overwrite=true` görseli değiştirir/siler). ZIP-TASK-12 yükleme yeniden açık; yalnız ZIP-TASK-12.md adım 6 güvenli yöntemi: önce görsel listesi yedeklenir, `overwrite` asla gönderilmez, DELETE yok, her adım geri okunur, kayıp görsel `listing_image_id` ile hemen geri eklenir ve koşu KIRMIZI ile durur. D-042 GEÇERSİZ; D-038 istisnası yeniden geçerli.

## D-044 — 2026-12-13 — Bileklik boyu her zaman 17–23 cm; teknik bilgi her zaman Sheet'ten
Samet: "bilekliklerde her zaman 17 - 23 al diğer tüm bilgileri ağırlık genişlik vs. hep tablodan çek".
- Tüm bilekliklerde boy varyantı ve boy kartı 17–23 cm (brand/SIZE_GUIDES.json güncellendi; eski 18–23 GEÇERSİZ). Sitede farklı boy yazsa da 17–23.
- Ağırlık, genişlik, yükseklik vb. tüm teknik bilgiler HER ZAMAN Google Sheet'ten alınır; site ile çelişirse Sheet esas, raporda yalnız not düşülür (soru açılmaz).
- Memento Mori Skull Bileklik (Samet, aynı gün): 925 gümüş seçeneğinde kafatası mikro altın kaplamalı gelir; Micro Gold Plated seçeneğinde bilekliğin tamamı kaplamalı.

## D-045 — 2026-12-14 — Haftalık gidişat ve yönlendirme raporu (ZIP-TASK-13)
Samet: "yeni görev ekle bunu her hafta tarasın ve bilgi versin bizi yönlendirsin". Her Pazartesi 09:00 önceki haftayı tarayan, salt okuma, Türkçe yönlendirme raporu → `automation/tasks/ZIP-TASK-13.md`, `reports/weekly/`. Öneriler karar değildir; canlı değişiklikler onay kuyruğuna gider.

## D-046 — 2026-12-15 — Her ürünün altın ikizi (Gold Plated ilanı)
Samet: "ürün hem normal 925 ayar olarak açılmalı hem de micro altın kaplama olarak… geçmiş ürünleri tarayıp micro altın kaplama olarak açılmamışsa drafta ekle." Her ürün için gümüş ilanın yanında ayrı bir "Gold Plated …" TASLAK ilanı açılır: varyant ve fiyat gümüşle birebir aynı; başlık, 13 etiket ve açıklama altın vurgulu; 1. görsel ChatGPT altın kapak (D-040). Yayını Samet yapar (D-021). 3 varyantlı kolyelerde Samet panelde kopyalar, ajan doldurur. Ayrıntı: `automation/tasks/ZIP-TASK-14.md`, araç `automation/scripts/gold_twin.py`.
- 2026-12-15 netleştirme (Samet): günlük standart üretim aynen sürer; altın ikizler ek iş olarak her gün 14:00'te **en eski üründen güncele** açılır; görsel tasarımı ajan yapar; teknik bilgiler Sheet'ten revize edilir; ham gerçek fotolar ve video zorunlu. Görevler Samet'e sorulmadan çalışır, Samet'e toplu rapor verilir.

## D-047 — 2026-12-16 — Etsy API'ye sipariş okuma izni (transactions_r)
Samet onayı ("evet", "izin verdim"). Etsy bağlantısına `transactions_r` eklendi: sipariş, adres, ölçü ve tutar **salt okunur**. Amaç: kargo formu bilgisini ve kâr tablosu satırını otomatik hazırlamak. Sipariş üzerinde yazma (gönderildi işaretleme, iade, mesaj) yok; bunlar Samet'te kalır. Alıcı adresi ve kişisel veri depoya yazılmaz, yalnız sohbette Samet'e verilir.

## D-048 — 2026-12-19 — Gidişat planı: satan alana öncelik, yorum, fiyat analizi, reklam ve Sevgililer Günü
Samet ("hepsine onay veriyorum", 2026-12-19), Etsy Stats/Ads okumasına dayalı 6 maddelik plana onay (`reports/daily/2026-12-19/ETSY_STATS_MANUAL.md`).
- Önceki kural: ZIP-TASK-01 Sheet'te sıradaki boyanmamış ürünü alır; ZIP-TASK-14 altın ikizleri en eski üründen güncele açar (D-046).
- Yeni kural:
  1. **Öncelik (ZIP-TASK-01 ve ZIP-TASK-14):** uygun adaylar arasında önce dini/Hristiyan temalı ürünler (aziz, İsa, Son Akşam, haç, melek, Meryem, dua vb.; Sheet adı veya site açıklamasıyla belli olan), sonra diğerleri; her grup kendi içinde eski sırasıyla. Gerekçe: 2/2 satış Gold Plated dini yüzük, en çok görüntülenen 6 ilanın 5'i dini tema. Kurallar (uydurma yok, tam görsel set, mükerrer kontrolü) aynen.
  2. **Yorum:** teslimden sonra memnuniyet mesajı TASLAĞI (ZIP-TASK-09, yorum için teşvik/baskı yok); gönderim mesaj başına Samet onayıyla.
  3. **Fiyat algısı:** ZIP-07 rakip fiyat aralığı ve "kalıcı indirim ↔ düşük liste fiyatı" karşılaştırması hazırlar. Y×2 formülü (D-003) DEĞİŞMEDİ; değişiklik ayrı Samet kararı ister.
  4. **Etsy Ads:** kampanya 30 gün dolana kadar değiştirilmez; 30. günde ilan bazlı değerlendirme + daraltma önerisi (karar Samet).
  5. **Sevgililer Günü:** 2027-01-15'e kadar erkek hediyesi yönlü SEO önerileri (yedek + onay kuyruğu; canlı değişiklik Samet onayıyla).
  6. Günlük ürün girişi aynen sürer.
- Uygulama durumu: UYGULANDI (görev dosyaları + onay kuyruğu A-044…A-047).

## D-049 — 2026-12-22 — İlk 2 siparişe yorum isteği
Samet: "2 sipariş var bu hafta teslim olur ve onları yoruma çektik mi tamamdır". O-4280971576 ve O-4278877064 teslim edildikten ≥24 saat sonra, Samet'in onayladığı İngilizce metinle (private/customer/CUSTOMER_MESSAGE_DRAFTS.md "REVIEW_REQUEST_V1") tek bir nazik yorum isteği gönderilir. Teşvik/indirim/hediye karşılığı yorum yok (Etsy politikası). Görev: zip-review-request (Claude in Chrome, kilit + hız kuralları). Metin onaylanmadan gönderim yok (A-044).

## D-050 — 2026-12-22 — İade/değişim kabul edilmez (kalıcı)
Samet: "her ürün özel ve kişiye özel üretilir, böyle olursa maliyetlerden dükkanı kapatırız". Mağaza iade/değişim politikası "kabul edilmez" olarak kalır; ajans bunu dönüşüm önerisi olarak tekrar getirmez. Güven açığı yorum, ölçü rehberi ve net üretim bilgisiyle kapatılır.

## D-051 — 2026-12-22 — Pinterest günlük yayın kritik
Samet: "Pinterest'teki yayınlama her gün yapılmalı ve dikkat edilmeli; izin verilir, izin isteği gönderebilirsin". ZIP-TASK-11 her gece koşar; koşu başında Samet'e bildirim gönderir (izin istemi gelirse onaylasın). Koşu kesilirse ertesi gün ilk iş elle tamamlanır; 15–21.12 boşluğu tekrarlanmaz.

## D-052 — 2026-12-22 — Günlük SEO yenileme, günde 10 ilan (ZIP-TASK-15)
Samet: "tüm zamanları düşünmek gerekiyor, zararı olmayacaksa yapılabilir; görev olarak ekleyip her gün 10 adet ürün güncellenmeli, bot olarak algılanmamalı". Kapsam: aktif ilanlarda yalnız başlık ve 13 etiket; yıl boyu geçerli ("gift for him", "mens ring", "anniversary gift" vb.) + sezonluk anahtar kelime ürün uyuyorsa. Yalnız resmi API (`automation/scripts/seo_refresh.py`), günde en çok 10 ilan, ilanlar arası 60–120 sn, her değişiklik öncesi yedek + geri okuma + rollback. Zarar vermemek için: ≥14 gün yaşlı, satış almamış, en çok görüntülenen 15 dışındaki ilanlar, en az görüntülenenden başlayarak; ilan 30 gün içinde ikinci kez değiştirilmez. Açıklama/fiyat/varyant/görsel değişmez. _COMMON yasağına bu görev için istisna.

## D-053 — 2026-12-25 — Çok dilli mağaza: 10 dil çevirisi (kalıcı)
Samet 2026-12-25: mağazada 10 ek dil açıldı (nl, fr, de, it, ja, pl, pt, ru, es, sv; varsayılan en-US). Karar:
- Mağaza genel metinleri (başlık, duyuru, hakkında, politikalar) her dile çevrilir (Chrome, Samet'in açık isteğiyle, ETSY_LIVE_LOCK).
- Mevcut her ilana 10 dilde başlık + açıklama + 13 etiket çevirisi eklenir (resmi API `listings/{id}/translations/{lang}`; İngilizce metin DEĞİŞMEZ).
- Her yeni ürün girişinde dil çevirileri, taslak oluşturulduktan hemen sonra ve "yayına hazır" bildiriminden ÖNCE eklenir (API çeviriyi yalnız var olan ilana yazabiliyor; "draft eklemeden önce" talimatı böyle uygulanır). Çeviri metni ürün klasöründe `listing/translations.json` olarak tutulur.
- Çeviriler ajans tarafından üretilir (ücretli API yok). Materyal kuralları her dilde geçerli: mikro altın kaplama asla gerçek altın gibi sunulmaz; ölçü/teslim uydurulmaz; teslim garanti olarak yazılmaz.
- Hız: API'de istekler arası ≥2 sn, günlük çeviri kotası görev dosyasında.
- 2026-12-26 ek (Samet): günlük kota 10 → 15 ilan; yeni aktif edilen ilanlar sıranın önüne alınır.


## D-054 — Haftalık Etsy Ads ilan kontrolü (2026-12-26, Samet)
- Karar: Her pazartesi Ads paneli (son 30 gün) okunur; eşiklere göre ilanlar reklamdan çıkarılır / yeniden açılır (≥500 gösterim ve CTR <%1 → kapat; ≥40 tık ve 0 sipariş → kapat; kapatılana organik sipariş → aç; sezonu geçen → kapat). Ajan kurallara göre **kendisi uygular**, sonra raporlar (Samet: "Kurallara göre kendin uygula").
- Kapsam dışı: bütçe, strateji, kupon, ilan metni/fiyat. Bütçe kararı ayrı (A-056).
- Uygulama: `automation/tasks/ZIP-TASK-17.md`; oturum zamanlayıcısı (30 gün sınırı, uygulama açık olmalı).
- Ek: 2026-12-26 Samet talimatıyla p7 taslak ürünlerinin (Sheet 210–229) satırları yayından önce sarıya boyandı (D-020'ye tek seferlik istisna).

## D-055 — 2026-12-27 — Som altın (14K / 18K / 24K) Etsy varyantı
Samet: "14k Som Altın 18K Som Altın 24K Som Altın varyantlarını ekleyelim tüm ürünlere … hergün 20 ürün güncelle"; fiyat yöntemi "Ağırlık × gram altın" seçildi, "kur farkını 8000 TL olarak al"; üretim süresi "aynı" (1–3 iş günü); 24K yüzük "yapar problem olmaz"; plan "evet onaylıyorum".
- Material & Finish seçeneğine 3 değer eklenir: `14K Solid Gold`, `18K Solid Gold`, `24K Solid Gold`. Mevcut değerler (925 Sterling Silver / Micro Gold Plated), ölçüler ve sıraları değişmez; gümüş ve kaplama fiyatlarına dokunulmaz.
- Fiyat (TL) = gümüş ağırlık (Sheet) × yoğunluk (14K 1,26 · 18K 1,50 · 24K 1,86) × gram fiyatı (24K 8.000; 18K 6.000; 14K 4.680) × 1,30 (işçilik+kâr) ÷ 0,50 (kupon payı) ÷ 0,85 (Etsy kesintisi). Kuruşa yuvarlanmaz, tam TL. Gram altın (piyasa) 8.000 TL'yi geçerse Samet'e bildirilir, yeniden hesap.
- Kapsam ve sıra: önce yüzükler (2 varyasyon, API yazabilir); her ürün bir kez — Gold Plated ilanı varsa ona, yoksa gümüş ilana. Kolye (3 varyasyon, zincir ağırlığı bilinmiyor) ve bileklik sonra, ayrı karar.
- Hız: günde 20 ilan (ZIP-TASK-18), insan hızı, geri okuma.
- Metin: açıklamada som altın satırı; "SOLID GOLD ON REQUEST" bloğu varyant bilgisini yansıtacak şekilde güncellenir; çeviriler (D-053) aynı satırla güncellenir. Mikro kaplama yine asla gerçek altın gibi sunulmaz; som altın yalnız Solid Gold seçeneği olarak anlatılır.
- **GEÇERSİZ (kısmen):** D-034'ün "varyant eklenmez" hükmü ve CLAUDE.md Kural 2'nin "Etsy varyantına eklenmez" cümlesi — yerine bu karar. Varyant kilidinin (Kural 4) "yeni materyal varyantı ekleme yasağı" yalnız bu 3 değer için kaldırıldı.

## D-056 — 2026-12-27 — Görsel alt text, günde 20 ilan
Samet: "ürün görsellerinde alt text yoksa onları da ekle her gün 20 ürün".
- Aktif ilanlarda 2.816 görselden 2.815'inde alt text yoktu (203 ilan).
- Yöntem: resmi API; mevcut görsel aynı listing_image_id + rank ile yeniden atanır, yalnız alt_text yazılır (yükleme/overwrite/silme yok). Araç: automation/scripts/alt_text.py; geri okuma sıra + metin.
- Alt text görsele bakılarak İngilizce yazılır; görünen dışında bilgi eklenmez; mikro altın kaplama asla "solid gold" yazılmaz.
- Görev: ZIP-TASK-19, her gün 17:30, 20 ilan (çok görüntülenen önce). Pilot 4649438186 (13 görsel) TAMAM.
- ZIP-TASK-18 (som altın) saati 11:00 → 12:30 (11:00'de ZIP-TASK-15 koşuyor).

## D-057 — 2026-12-28 — Samet'in toplu cevapları (Q-60, A-084, A-085, A-086, A-090)
- **Q-60 (Herakles/Zeus iki tonlu):** Samet: "görselde ki gibi kalsın olması gereken onlar sonra micro altın kaplamaları da yaparsın". 925 gümüş varyantında aksesuarlar görseldeki gibi altın kaplamalı gelir; mevcut taslak/ilan metinleri doğru. Mikro Altın ikizleri (Heracles, Hermes, Spartan, Zeus) tamamen altın olarak açılabilir → ZIP-TASK-14 kuyruğunda BLOCKED_Q60 → PENDING. Q-60 KAPANDI.
- **A-085 Arcus kelepçe:** ölçüler S (19 cm), M (20 cm), L (21 cm); ilanda inç ile birlikte: "S (19 cm / 7.5 in)", "M (20 cm / 7.9 in)", "L (21 cm / 8.3 in)". Kategori Cuff Bracelets (1198), varyant: boy × materyal (6 kombinasyon). Yeni API şablonu `cuff` (etsy_draft.py, operations/etsy_api/templates/cuff_*.json). Yalnız Arcus ve sonraki açık uçlu kelepçeler için; zincir bileklikler D-039 (17–23 cm) ile devam.
- **A-086 kolye kopyaları:** 4650435334, 4650441375, 4650441259, 4650441097 (Samet panelde kopyaladı, taslak) → Poseidon, Hermes Kanatlı, Medusa, Zeus kolyeleri `etsy_draft.py --into` ile doldurulacak.
- **A-084:** Gold Broken Throne (4649438186) başlık/açıklama "Three Black Stones" → "Two Black Stones" ONAYLANDI.
- **A-090:** Saint Michael kolyeleri (4620815387, 4631541242) kapak testi ONAYLANDI (tek değişken, eski kapak yedek, 14 gün sonra karşılaştırma).
- Zeus, Hermes, Spartan, Herakles yüzükleri Samet tarafından yayınlandı (API: active). John'a som altın teklifi Samet tarafından elle gönderildi.

## D-058 — 2027-01-02 — 15 günlük %45 mağaza indirimi + otomatik tekliflerin yenilenmesi (Samet)
- Neden: 2 alıcı sepette "The price of this changed" hatasıyla ödeme yapamadı (1 satış kaybı). Her gün yenilenen 24 saatlik indirim ve TL fiyatlar sepet fiyatını sık değiştiriyor; Samet'in kararı: uzun süreli indirim + teklifleri yeni kodla yeniden başlatmak.
- Günlük indirim HAPPYSALE2 2 Ocak 23:00'te erken bitirildi. Yeni mağaza geneli satış: **ZIP15DAYS45JAN**, %45, tüm ilanlar, 3 Ocak 2027 00:01 – 17 Ocak 2027 (15 gün).
- Eski otomatik teklifler durduruldu (ABAN50, FAV50, SHOP50, THANK50 — Paused; daha önce gönderilmiş kodlar Etsy kuralı gereği süreleri dolana kadar geçerli). Yeni teklifler %50: **CARTJAN50** (terk edilmiş sepet, son 30 gün dahil), **FAVEJAN50** (favori), **SHOPJAN50** (ilgili alıcı), **THANKSJAN50** (teşekkür, son 90 gün dahil).
- ZIP-TASK-03: uzun süreli %45 satış aktifken yeni günlük kampanya AÇMAZ, yalnız raporlar. 17 Ocak'ta bitince günlük kampanyaya (ZIPDAILY, %45) otomatik devam edilir (Samet, 2027-01-02).
