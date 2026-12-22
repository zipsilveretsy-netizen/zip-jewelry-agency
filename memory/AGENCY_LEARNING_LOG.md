# AGENCY_LEARNING_LOG
Kaynak: D-018 · Görev tanımları: automation/tasks/ · Yazım: en yeni kayıt üstte, tarihli (Europe/Istanbul).
Müşteri kişisel verisi bu dosyaya yazılmaz (yalnız anonim kimlik + sayı; ayrıntı private/).

- 2026-12-11 · ZIP-TASK-02: Etsy editör açıklamasını yerel listing.json ile normalize-hash karşılaştırmak hızlı ve güvenilir (5/5 eşleşti); attribute'lar radio + typeahead input'larından okunuyor, 'Show all attributes' kapalıyken Recipient görünmüyor.

- 2026-12-11 · A-002: Etsy attribute temizliğinde JS ile 'Remove value' + 'Publish changes' güvenilir; koordinatla tıklama pencere boyu değişince boşa gidiyor (Kanji ilanı). Kaydı her zaman 'successfully updated' bildirimiyle doğrula.
- 2026-12-11 · Claude masaüstü uygulamasında AppData sanallaştırılıyor: MSI kurulumları 0x80070003 ile düşüyor. Araçları AppData dışına (C:\Users\Administrator\tools) zip/embeddable olarak kur.

- 2026-12-11 · zip-day-2000: Etsy Orders 'Completed' sekmesi varsayılan filtre 'All' iken boş → mağazada hiç sipariş yok; müşteri paketi 3 sayfa okumayla biter.
- 2026-12-12 · Etsy Open API v3 envanteri en fazla 2 varyasyon kabul eder; 3 varyasyonlu kolye şablonu API ile kurulamaz (Q-53).
- 2026-12-12 · ChatGPT, "EXACT … Etsy hero … reproduce exactly" kalıbını bazı ürünlerde "fraud/scam" olarak reddedebiliyor (Vitruvius red, Mühür kabul). Red aşılmaya çalışılmaz; Samet'e bildirilir.
- 2026-12-12 · ZIP-TASK-02: Kopya ilanı API ile doldurmak metin/görsel/video/attribute'u değiştirir ama 3 varyasyonlu envanteri (fiyat, SKU) değiştiremez; QC fiyatı readback'ten ayrıca doğrulamalı.
- 2026-12-12 · Etsy API başlıkları HTML-escape döndürür (`&#39;`); readback karşılaştırması unescape ile yapılmalı (etsy_draft.py düzeltildi).
- 2026-12-12 · Çok yapraklı çiçek kabartmalarında ChatGPT 5 yapraklı sakura'ya kayıyor; promptta yaprak sayısı + "NOT cherry blossom" + pozu en net referansla eşlemek v2'de çözdü.
- 2026-12-12 · ZIP-TASK-02 ek p1: yüzük şablonu (2 varyasyon) API ile uçtan uca temiz çıktı — fiyat, varyant, attribute 4/4 doğru; kolyelerdeki fiyat/SKU sorunu yüzüklerde yok. listing_validator yüzüklerde `--ring` bayrağıyla çalıştırılmalı.
- 2026-12-12 ZIP-TASK-11: Benzersiz başlıklı 30 satırlık CSV hata vermeden kabul edildi; gerçek oluşturma yarın panolardan doğrulanacak.
- 2026-12-12 · ek p2: 3 referanslı (2 stüdyo + 1 gerçek) ChatGPT kapakları 3/3 ilk denemede KABUL; sıcak ışıklı sahnede gümüş şampanya rengine kayıyor → global doygunluk %80 yeterli.
- 2026-12-12 · brand/SIZE_GUIDES.json bileklik boyları (18–23 + "+1 cm") D-039 varyantıyla (17–23) uyuşmuyor; bileklik boy kartı güncellenmeden üretilmemeli.
- 2026-12-12 Etsy API: bölüm (section) oluşturmak shops_w scope ister; mevcut token listings_r listings_w shops_r.
- 2026-12-13 ZIP-API-ANALYTICS: "Gold Plated" öneki şablon başlıkları 16–20 kelimeye çıkarıyor (18 ilan); API başlıklarda apostrofu &#39; olarak döndürüyor.
- 2026-12-13 ZIP-TASK-01: Sheet'teki aday havuzu bitti (satır 95); yeni ürün gelmeden günlük üretim boş koşar. Registry stage alanı Sheet boyamasıyla birlikte güncellenmeli (9 kayıt eski kalmıştı).
- 2026-12-13 ZIP-TASK-02: p2 partisi QC eşiğinden (00:05) önce yayınlandı; QC yayın sonrası yapıldı. `py -I` PYTHONIOENCODING yok sayar → betikler `py -I -X utf8` ile çalıştırılmalı.
- 2026-12-13 ZIP-TASK-01 p3: Drive kök klasörü (embeddedfolderview) yeni ürün klasörlerini ad ile listeler; Drive bağlayıcısı bu paylaşılmış klasörleri aramada göstermiyor. AI kapakta yönelim hataları (kafatası yönü, zincir bağlantı ekseni, tırnak sayısı) yalnız zoom karşılaştırmasıyla yakalanıyor — her kapakta zoom şart.
- 2026-12-13 ZIP-TASK-02 p3: Taslak sonradan düzenlenince (açıklama, görsel) DRAFT_READBACK.json yenilenmiyor; QC eski geri okumayla çalışıyor → düzenleme sonrası readback yazılmalı. Git Bash 'date' TZ=Europe/Istanbul'u çözmüyor (GMT verir); saat için PowerShell Get-Date kullan.
- 2026-12-14 ZIP-API-ANALYTICS: altın sürüm ilanlarda 'Gold Plated' öneki ikinci kez eksik çıktı (Seal Necklace) — taslak oluştururken altın varyant başlık kontrolü ZIP-TASK-01/02'ye eklenmeli.
- 2026-12-14 ZIP-TASK-12 gece: D-043 güvenli yöntem 2 ilanda sorunsuz çalıştı (yeni rank1 → eski kapak listing_image_id rank2, overwrite yok). ChatGPT bir istemde 2 seçenek verebiliyor; JS ile art arda iki a[download] Chrome'un çoklu indirme engelini tetikliyor — tek seferde tek indirme yap.
- 2026-12-14 ZIP-TASK-01: etsy_api.py get yolu /application öneksiz verilmeli (/listings/<id>); önekli yol 404 döner.
- 2026-12-14 ZIP-TASK-11: hata içermeyen toplu CSV (12.12) Pinterest'te 30/30 oluştu; pano pin sayısı manifest dağılımıyla karşılaştırılarak doğrulama yapılabiliyor.
- 2026-12-14 p4: 12 AI kapak ilk denemede kabul — sahne+STRICT FIDELITY promptu ve 2 web + 1 gerçek referans iyi çalışıyor; Last Supper gibi aynı adlı farklı tasarımlarda başlıkta form farkı (Signet/Band) mükerrer görünümü önlüyor.
- 2026-12-14 ZIP-TASK-02: 12 ürünlük partiyi 3 bağımsız zip-05 alt-ajanına bölmek ~5 dk sürdü; Sheet Y değerleri yerel snapshot xlsx'ten okunabiliyor (openpyxl için tools/python312).
- 2026-12-15 · A-033 kritik QC bulgusu açıkken 3 kolye Active oldu; analytics görevi fiyat okumadığından yalnız state üzerinden yakalayabildi → yayın öncesi kuyruk kapanışı ile Active listesi çapraz kontrol faydalı.
- 2026-12-15 ZIP-TASK-12: chatgpt.com indirme engeli varken blob görsel pano/yerel aktarımla da alınamıyor; tek çözüm Samet'in site izni. Engel sürerken puanlama yine yapılıyor, skipped birikiyor.
- 2026-12-15 ZIP-TASK-01: Sheet kuyruğu boşaldı (2–123 tamam); günlük üretim artık firma sahibinin yeni satır eklemesine bağlı — 1000+ hedefi için asıl darboğaz kaynak girişi.
- 2026-12-15 ek p5: iki ChatGPT sekmesinde paralel kapak üretimi + sekme başına tek indirme sorunsuz çalıştı (7/7 ilk deneme KABUL, ~25 dk). Aynı adlı farklı tasarımda (Maça Ası) site metni ('yazısız' ↔ 'ACE OF SPADES bandı') + foto yan yana ayrımı kesinleştiriyor.
- 2026-12-15 p5: Etsy API ilanda en az 1 görsel bırakılmasını şart koşuyor (DELETE son görsel → 400). fill_copy artık son eski görseli yeni yüklemeden sonra siliyor.
- 2026-12-15 QC p5: 3 paralel zip-05 alt-ajanı 7 ürünü ~5 dk'da kontrol etti; Python PATH'te yok → C:\Users\Administrator\tools\python312\python.exe.
- 2026-12-16 analytics: snapshot fiyat alanı içermediği için 'Active ama fiyatı teyitsiz' durumları (A-033, A-039) 2 gündür KIRMIZI kalıyor; readback'e fiyat eklenmesi IMPROVEMENT_BACKLOG'da.
- 2026-12-16 ZIP-TASK-12: ChatGPT'de aynı sayfada art arda 2 JS indirmesi Chrome'un çoklu indirme engelini tetikliyor; her sekmede tek indirme + gerekirse yeni sekmede aynı sohbet. 3 sekmede paralel üretim 15 ilanı ~70 dk'da bitirdi.
- 2026-12-16 ZIP-TASK-01: `sheet_mark_candidates.py` Etsy SKU'su Sheet adından kısa olan ilanları (ör. "Samurai Moon") eşleştirmiyor; Active doğrulamasında ilan ID ↔ registry ↔ Sheet URL (A sütunu) de kullanılmalı. Elle fiyat girilen ilanlarda Adım 0'da envanter fiyatı da okunmalı.
- 2026-12-17 ZIP-API-ANALYTICS: rakip dini takı ilanlarında 'Protection/Catholic' niyet kelimeleri ve gram ağırlığı güven sinyali olarak öne çıkıyor; Saint Michael ailesi 5 gündür favorisiz → görüntülenme var, dönüşüm sorunu.
- 2026-12-17 ZIP-TASK-12: Her üründe yeni sohbet + sekme başına tek JS blob indirmesi sorunsuz çalıştı (8/8 ilk denemede KABUL). Etsy eşit rank'te eski kapağı bazen 3. konuma koyuyor (kayıp yok). Altın ilanların gerçek fotolarında zincir gümüş — AI kapakta zincir gümüş bırakılıyor.
- 2026-12-17 ZIP-TASK-01: Yeni ürünlerin Drive klasörleri "Ürün Görselleri" kökünde (eskiler "yapılanlar" altında); arama bağlayıcısı başlıkla bulamadı, embeddedfolderview ile kök listelendi. ChatGPT iki seçenekli yanıtı canvas ile tek PNG olarak indirmek çoklu indirme engeline takılmadı. Gerçek foto ile stüdyo render çeliştiğinde (Armory) AI render'a uyuyor — promptta gerçek fotoyu esas al.
- 2026-12-17 ZIP-TASK-02: price_match.py Sheet'i değil registry'yi okuyor — bağımsız fiyat doğrulaması için Sheet snapshot xlsx ayrıca okunmalı. listing_validator.py dosya yolu ister, Windows'ta `-X utf8` gerekir.
- 2026-12-18 ZIP-API-ANALYTICS: QC'de KRİTİK kalan kolye kopyaları (A-041) onay kapanmadan Active görünüyor — yeni ilan listesini açık A-kayıtlarındaki listing_id'lerle çaprazlamak kırmızıyı erken yakalıyor.
- 2026-12-18 ZIP-TASK-12: Etsy CDN görselleri API oturumunun (Authorization başlıklı) requests session'ıyla indirilince bazıları XML AuthenticationRequired dönüyor; CDN için başlıksız ayrı session kullan. Bu gecenin 15 ilanının 13'ü zaten D-040 AI kapaklı — ZIP-TASK-01 sonrası ilanlarda gece taraması çoğunlukla kept çıkıyor.
- 2026-12-18 ZIP-TASK-01: sheet_mark_candidates.py, Samet'in panelde kısa SKU girdiği ürünleri (ör. 'Memento Mori' ↔ 'Memento Mori Kolyesi') kaçırıyor; registry listing_id → API state + Sheet A URL eşleştirmesi güvenilir yedek.
- 2026-12-19 ZIP-API-ANALYTICS: 6 favorinin tamamı mitoloji/savaşçı temalı; altın ikizler (ör. Gold Dragon Red Stone) gümüş ikiz favori alırken 0 görüntülenmede.
- 2026-12-19 ZIP-TASK-12: ZIP-TASK-01 sonrası açılan 15 ilanın tamamı kept (D-040 kapakları rakip ortalamasının üstünde); tek ilanda gümüş+altın varyantlı ürünlerde (ör. Life is Beautiful) altın kapak ihlal sayılmaz — renk kuralı yalnız ayrı ikiz ilanlar için.
- 2026-12-19 ZIP-TASK-01: Sheet 3 gündür yeni ürün içermiyor (son satır 153); üretim hattı firma sahibinin yeni ürün girişine bağlı — darboğaz kaynak tarafında.
- 2026-12-20 · ZIP-API-ANALYTICS: Etsy tag'leri 20 karakterde kesilince ('necklac', 'pendan') arama eşleşmesi kaybolur — tag üretiminde ≤20 kontrolü kesmek yerine yeniden yazmalı.
- 2026-12-20 ZIP-TASK-01: Sheet'teki tüm boyanmamış ürünler ek koşularda taslağa alınmış; 06:00 koşusu yeni ürün girişi olmadan iş üretmiyor — darboğaz Samet'in taslakları yayınlaması ve firma sahibinin yeni ürün girişi.
- 2026-12-21 (ZIP-API-ANALYTICS): İlan sayısı +21 artarken görüntülenme +61; son 7 günün 90 ilanı yalnız 38 görüntülenme aldı — yeni ilan keşfi yavaş, dini tema trafiği taşıyor.
- 2026-12-21 ZIP-TASK-12: 4. gecede de D-040 kapakların hepsi ≥8 — TASK-01'de AI kapak zorunlu olduğundan gece taraması fiilen yalnız doğrulama; aktif ilan artışı (131→152) kuyruğu uzatıyor.
- 2026-12-21 ZIP-TASK-01: Samet 4 taslağı yayınladı → Sheet tamamen sarı; üretim hattı firma sahibinin yeni Sheet girişine bağlı (3. gün üst üste aday yok).
- 2026-12-21 (ZIP-TASK-13): ilan sayısı 64→152 olurken günlük görüntülenme ~50'de sabit; 88 yeni ilan 33 görüntülenme. Ölçek tek başına trafik getirmiyor; keşif (Pinterest, SEO, vitrin) önce.
- 2026-12-22 ZIP-API-ANALYTICS: Altın ikizler günün trafiğinin %45'ini aldı (+37/82, dün +15/61); ikiz yayınlamak trafiği artırıyor ama favori dönüşümü hâlâ zayıf (net +1). Valkyrie ikizinde favori geri alma ilk kez görüldü.
- 2026-12-22 ZIP-TASK-12 gece: 15/15 D-040 AI kapak rakip üstü (8–9); ince zincir bilekliklerde ürün alanı düşük kalıyor ama rakipler daha zayıf.
- 2026-12-22 (ZIP-TASK-01): 3. gün üst üste Sheet boş; üretim hattı firma sahibinin yeni ürün girişine bağlı (1000+ hedefi için darboğaz kaynak girişi).
- 2026-12-23 ZIP-API-ANALYTICS: trafik +81/gün sürerken favori 3 gündür net ≤+1; görüntülenme artışı tek başına dönüşüm göstergesi değil — mitoloji ilanları (%3,86) dini temadan (Saint Michael 174/0) daha iyi dönüşüyor.
