# ZIP-TASK-12 — Görsel satış denetimi + profesyonel AI kapak (D-038, 2026-12-12)
Sorumlu: ZIP-03 (görsel) + ZIP-01 (rakip). Samet: "her ürün girişi yaptıktan sonra site görsellerini tara, bu görseldeki ürünlere göre rakiplere bak, bu görseller satış yapmaz ise yapay zekâ kullanarak profesyonel görsel oluştur ve ürüne ekle, ilk başa gelsin … ben ürünleri aktif ettim dediğimde tara … profesyonel olmalı."
Onaylı örnek (stil referansı): Saint Mark altın kaplama → `products/saintmark-aslani-yuzugu/VISUAL_PRODUCTION/10_AI_MOCKUPS/SAINTMARK_GOLD_01_HERO_AI_v1.jpg` (prompt aşağıda).

> **Yükleme AÇIK (D-043, 2026-12-13; D-042 GEÇERSİZ).** Yalnız aşağıdaki 6. adımın güvenli yöntemiyle.

## Tetikleme
- **D-040:** Yeni üretimde kapak zaten ZIP-TASK-01'de her zaman ChatGPT mockup'ıdır; Tetik A'da puan ≥8 olsa bile kapak ChatGPT mockup değilse üretilir.
- **A — Her ürün girişi (taslak):** ZIP-TASK-01 her ürün için Etsy Draft'ı oluşturup geri okuduktan sonra bu görevi o ürün için çalıştırır (ek koşular dahil). Taslakta değişiklik serbesttir (Draft).
- **B — Samet "aktif ettim / aktif ettik" dediğinde (her oturumda):** O sırada Etsy'de **Active** olan bütün ilanlar taranır (API: `/shops/69025182/listings?state=active`, sayfalı). Bu tetik sohbetten gelir; oturum bu dosyayı okuyup uygular.

## Adımlar (ürün başına)
1. **Site görselleri:** ürünün web sitesi görselleri (`01_WEBSITE_IMAGES/`, yoksa site sayfası) + ilandaki mevcut kapak (API `/listings/<id>/images`, rank 1). `contact_sheet.py` ile bak.
2. **Rakip taraması (yalnız resmi API, Chrome'da Etsy AÇMA — D-028):** `GET /listings/active?keywords=<2–4 anahtar kelime: figür/sembol + ring/necklace + sterling silver>&sort_on=score&limit=25` → ilk 10–15 ilanın rank-1 görselini (`/listings/<id>/images`) indir, temas sayfası yap. İstekler arası ≥1 sn; ürün başına ≤40 istek. Rakip görseli kopyalanmaz, yalnız yaklaşım çıkarılır. Özeti `reports/market/COMPETITOR_VISUALS_<tarih>.md`'ye ekle.
3. **Karar — "Kapak satar mı?"** Puan (0–10): kare/ortalı (Etsy 4:5 kırpar) · ürün kadrajın ≥%60'ı · ön yüz/figür küçük resimde okunur · koleksiyona uygun sahne/doku/ışık · rakip ilk 10'un ortalamasından iyi. Geniş 16:9 render, düz gri/beyaz stüdyo, küçük ürün, bulanık telefon fotoğrafı = **satmaz**. Puan ≥8 → dokunma, raporla. <8 → adım 4.
4. **AI kapak üret (ChatGPT web, Zip Silver hesabı, ücretli API YOK):** ≥2 referans (web render + düzenlenmemiş gerçek foto; altın kaplama ilansa altın render). Prompt: `brand/visual/AI_MOCKUP_PROMPTS.md` §01 HERO + rakip analizinden seçilen kazanan stil (tematik koleksiyon sahnesi / dokulu makro / koyu stüdyo / elde makro) + **STRICT PRODUCT FIDELITY**. Altın kaplama görselde altın rengi olabilir ama metinde asla "solid gold" yok (D-019/D-034/D-035).
5. **Sadakat kontrolü (zorunlu, D-012/D-022):** referansla yan yana + zoom: yazılar harfi harfine, figür, sembol, taş, çerçeve, omuz süsleri, oran. Fark = RED, promptu düzelt, en fazla 3 deneme; 3'te de RED → kapak değişmez, rapora "AI kapak üretilemedi".
6. **Ekle, 1. sıraya koy (API, güvenli yöntem — D-043):** 1254 px PNG → Lanczos 2000×2000 JPG.
   a. Önce `GET …/images` ile tüm görsellerin `listing_image_id` ve sırasını kaydet (rapora yaz) — geri dönüş listesi.
   b. `POST /shops/69025182/listings/<id>/images` `image=<jpg>` `rank=1`. **`overwrite` ASLA gönderilmez** (Etsy: overwrite=true o sıradaki görseli değiştirir/siler).
   c. Geri oku. Etsy aynı sıra numarasında eski görseli önce listeler (küçük id önce). Yeni görsel listede 1. değilse: eski kapağı `POST …/images` `listing_image_id=<eski kapak id>` `rank=2` (overwrite YOK) ile yeniden ata, geri oku.
   d. Kontrol: (i) listede 1. görsel = yeni kapak, (ii) a'daki her `listing_image_id` hâlâ ilanda. Eksik görsel varsa hemen `POST …/images listing_image_id=<id> rank=<eski sıra>` ile geri ekle (tek deneme), sonra raporun ilk satırı `KIRMIZI:` ve gece koşusunu durdur.
   e. c adımı HTTP 4xx verirse tekrar deneme yok: d kontrolünü yap; yeni kapak 2. konumda kalabilir (zararsız), rapora "kapak 1. sıraya alınamadı" yaz ve bir sonraki ilana geç; aynı hata 2 ilanda olursa geceyi durdur.
   Hiçbir görsel silinmez (DELETE yok). İlanda ≥1 düzenlenmemiş gerçek foto kalır; toplam görsel 20'yi geçecekse yükleme yapma, rapora yaz.
7. **Kayıt:** `VISUAL_PRODUCTION/10_AI_MOCKUPS/` (medya git'e girmez), prompt + karar `VISUAL_PRODUCTION/05_EMPTY_AI_SCENES/PROMPTS.md`, registry `hero_image`, `reports/daily/<tarih>/ZIP-TASK-12.md` (ürün · eski kapak puanı · rakip özeti · yeni kapak · deneme sayısı · listing id).

## Sınırlar
- Canlı (Active) ilanda yapılabilen TEK değişiklik: yeni kapak görseli eklemek ve 1. sıraya koymak (D-038, Samet'in kalıcı onayı). Başlık, fiyat, varyant, açıklama, etiket, video, diğer görseller DEĞİŞMEZ; görsel silinmez.
- Hız: Etsy API ≤10 istek/sn; B tetiklemesinde günde en çok 15 ilanın kapağı değiştirilir, ilan arası ≥60 sn; fazlası ertesi güne kuyruğa (`operations/TASK_QUEUE.json`). 429 / hata → dur, KIRMIZI.
- ETSY_LIVE_LOCK alınır, bitince bırakılır. Kolyeler dahil (görsel ekleme API'de varyant sınırına takılmaz).
- Uydurma yok: AI görsel ürünü değiştiremez; şüphede RED.

## Onaylı örnek prompt (Saint Mark altın kaplama, 2026-12-12, deneme 1/3 KABUL)
Referanslar: altın render (ilan kapağı), web detay render (a2), gerçek foto. "Create an image. Premium Etsy hero product photograph of the EXACT gold-plated sterling silver signet ring shown in the attached references … warm yellow-gold plated finish of reference 1, dark oxidized recesses kept. Scene: ring upright, 3/4 front, aged dark Venetian marble ledge; blurred Venice golden hour (Doge's Palace arches, San Marco bell tower), warm bokeh, faint candle. Warm light upper left, contact shadow + subtle reflection. Tight macro, ring ~70% of frame, perfectly centered (Etsy 4:5 crop), shallow DOF, photorealistic 1:1." + STRICT PRODUCT FIDELITY (ST. MARK, PAX TIBI MARCE / EVANGELISTA MEVS, kanatlı aslan, kitap, kalkan çerçeve, barok kıvrımlar, omuzda haç; ekleme yok; el/insan/yazı/filigran yok).


## Gecelik tarama (2026-12-12, Samet: "Evet, başlat")
Zamanlı görev `zip-task-12-cover-audit` her gece 02:00 (~02:10): Tetik B'yi gecede en çok 15 aktif ilanla yürütür; ilerleme `operations/COVER_AUDIT.json`, rapor `reports/daily/<tarih>/ZIP-TASK-12-gece.md`. 52 ilan ≈ 4 gece; sonra yalnız yeni aktif ilanları işler.

## ONAYLI TEK SEFERLİK — A-090 kapak testi (D-057, 2026-12-28; 2026-12-29 02:00 koşusunda yap)
Saint Michael Necklace 4620815387 ve Gold Plated Saint Michael Necklace 4631541242: tek değişkenli kapak testi. Mevcut görsel listesini yedekle (`backups/cover-audit/`), gerçek ürünün yakın ön görünüşlü kapağını (altın ilanda altın kapak, D-040/D-012 bariyerleri) adım 6'daki güvenli yöntemle 1. sıraya koy; eski kapak 2. sırada kalır. Başlık/etiket/fiyat DEĞİŞMEZ. Başlangıç metriklerini (views, num_favorers) `operations/COVER_TESTS.json`'a yaz; değerlendirme 2027-01-12 (14 gün). Bu iki ilan gecenin 15 ilanlık bütçesine dahildir.
