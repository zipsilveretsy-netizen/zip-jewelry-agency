# KONTROL.md — Medusa Karanlık Güç Kolyesi / Medusa Necklace (medusa-karanlik-guc-kolyesi)
Kontrol eden: ZIP-05 (ZIP-TASK-02, parti 2026-12-29-0600, koşu 2026-12-29-qc, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (paket), ZIP-06 (panel kopyası --into, ZIP-TASK-01) · Tarih: 2026-12-29 (QC 08:01–08:10)
Yöntem (D-028): Etsy/Chrome/API/Sheets/Drive'a girilmedi. Kaynak: yerel paket, `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-29T06:35:59+03:00), Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-29.xlsx` (salt okuma), `operations/FX_RATE.json` (51.648), `operations/translations/work/4650441259.json`.
Listing ID: 4650441259 (draft, D-057 kopyası) · Puan: Görsel 24/30 · SEO 24/25 · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **66/100** · **FAIL (kritik: fiyat + SKU kalıntısı)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot 236 (H=925 Ayar Gümüş, C=…-925, Y=209.27), 237 (H=Mikro Altın Kaplama, C=…-gold, Y=262.03); A=https://zipjewelrydesign.com/medusa-karanlik-guc-kolyesi |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | 236–237 dolgu yok |
| K03 ⚑ | Etsy mükerrer ürün kontrolü yapıldı (canlı + taslak) | GEÇTİ | Registry tek kayıt ZJ-115. Medusa **yüzükleri** (ZJ-027 medusanin-yuzuk, ZJ-102 medusa-efsanesi-yuzuk) ayrı ürün; ortak etiket yalnız 'greek mythology'; yüzük metni sızmamış. Canlı tarama D-028 gereği yok |
| K04 | Ürün adı doğru | GEÇTİ | "Medusa Necklace" (card.json); TR adın "Karanlık Güç" kısmı başlıkta yok — kabul edilebilir |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | Taş kesen bakış, yılan saç = koruyucu/dönüştürücü enerji, koyu gümüş tonları, "her kıvrımında antik hikâye" → THE STORY aynı |
| K06 | Ürün hikâyesi doğru (kaynakta olmayan iddia yok) | GEÇTİ | Ek iddia yok. Altın boyun bandı metne yazılmamış (doğru) |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=20mm, F=33mm (cm sütununda mm) ↔ açıklama 20/33 mm, 09_details, 10 dil çeviri aynı. Site ~35 mm (Sheet esas) |
| K08 ⚑ | Ölçü birimleri doğru (çift birim yok) | GEÇTİ | validator OK |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet 13 gram ↔ "approx. 13 g". Site ~18 gr diyor → çelişki (Sheet esas; firma sahibine soru) |
| K10 | Google Drive klasörü doğru | GEÇTİ | 1EQjh3zX… = registry; IMG_4359–4362.HEIC + IMG_4364.MOV |
| K11 ⚑ | Gerçek ürün fotoğrafları doğru ürüne ait | GEÇTİ | 03_real_unedited, 13_real, 14_real açıldı: yılan saçlı Medusa başı, boyuna dolanmış yılanlar, rolo zincir — render ile aynı ürün |
| K12 ⚑ | Gerçek ürün videosu doğru ürüne ait | GEÇTİ | video_etsy.mp4 11.4 sn ← IMG_4364.MOV (11.5 sn); kare açıldı: aynı Medusa kolye. Readback videos=1 |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | ONAY BEKLİYOR (−6) | **Kapak (01_hero, AI):** yüz, yılan saç düğümleri, ağzı açık yılan başları, boyun/taban yılan halkası gerçekle uyumlu; **altın ton yok** (TASK-01 iddiası doğrulandı). Bail kapakta büyük ve kıvrım oymalı; gerçekte küçük yivli (−3). **04_web (site render, 3000 px):** çene altı–boyun geçişinde belirgin **sıcak/altın-bronz bant** var; görselin geri kalanı nötr gümüş. 02_studio'da aynı bölge daha hafif. Gerçek fotolarda (03/13/14) aynı yerde çene-boyun **ek yeri/kademesi** var, ton gümüş/oksit; 14_real'de hafif açık yansıma. Altın aksan mı gölge mi kesin ayırt edilemiyor → paketin kendi kaydı da çelişkili (listing.json sources: "render'daki **altın boyun bandı** gerçek gümüş fotoda yok"; TASK-01 raporu: "gölge/yansıma, altın bant değil"). Poseidon emsali (altın taçlı render setten çıkarıldı) ile tutarlılık için 04_web çıkarılmalı/düzeltilmeli (−3) |
| K14 ⚑ | Gravür ve semboller korunmuş | GEÇTİ | Gravür/yazı yok; eklenen damga/logo yok |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun (ETSY_POLICY.md) | GEÇTİ | Düzenlenmemiş gerçek foto 4 (03, 13, 14, 15); mockup beyanı var |
| K16 | SEO başlığı uygun | GEÇTİ | Ürün adı başta, materyal, ayırt edici detay (snake hair) |
| K17 | Başlık ≤15 kelime | GEÇTİ | validator: 13 kelime / 92 karakter |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | Readback 13 = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | validator OK |
| K20 | Açıklama marka standardına uygun | GEÇTİ (not, −1 SEO) | Bölümler tam. Etiketler kaynakla ilgili ('protection pendant' ← "koruyucu enerji", 'dark jewelry' ← "Karanlık Güç", 'gorgon'). Yalnız 'gift for her' kaynakta yok (IB-021; küçük) |
| K21 ⚑ | Materyal bilgileri doğru (Micro Gold ≠ gold) | GEÇTİ | "micro gold plating over 925 sterling silver"; 10 dilde kaplama olarak |
| K22 | Etsy Attributes doğru | GEÇTİ | Material multi = Sterling silver + Gold, Gold solidity = Gold plated, Spinner = No (standart; gerçek altın beyanı yok) |
| K23 | Mağaza bölümü doğru | GEÇTİ | 61559229 = Mythology Necklaces |
| K24 ⚑ | 925 Ayar Gümüş fiyatı doğru | **KALDI** | Beklenen 209.27×2×51.648 = **21.616,75 TL**; readback **19.897,00 TL** (Double Axe kalıntısı) |
| K25 ⚑ | Mikro Altın Kaplama fiyatı doğru | **KALDI** | Beklenen 262.03×2×51.648 = **27.066,65 TL**; readback **23.640,00 TL** (Double Axe kalıntısı) |
| K26 ⚑ | Para birimi doğru (USD) | GEÇTİ | TL mağaza (D-019); yöntem doğru, değer yanlış |
| K27 ⚑ | Varyant yapısı bozulmamış (önce/sonra) | GEÇTİ (kısmi) | variants=20 (2×2×5); before/after dosyası yok |
| K28 ⚑ | Önceki üründen kalan içerik yok | **KALDI** | Fiyat + SKU ('Keskin Balta Kolye', A-092) kalıntı. Metin, etiket, 10 dil çeviri temiz (axe/balta çok dilli arama 0) |
| K29 | Görsel sıralaması doğru | GEÇTİ | UPLOAD_ORDER 11 + ambalaj = readback 12; 1. AI kapak, 3. gerçek foto |
| K30 ⚑ | Etsy taslağı kaydedildi ve yeniden açılarak doğrulandı | **KALDI** | state=draft, all_ok=false (prices=false) |
| K31 ⚑ | Yayın onayı alındı (APPROVAL_QUEUE ID) | UYGULANAMAZ | QC FAIL |

Diğer: Registry ZJ-115 status=READY_FOR_DRAFT / stage=ETSY_DRAFT çelişkili (−1 teknik).

**Puan dökümü:** Görsel/sadakat 24/30 (bail −3, 04_web altın-ton belirsizliği −3) · SEO/içerik 24/25 ('gift for her' −1) · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **66/100**

**Sonuç:** REVISION_REQUIRED (QC: **FAIL — kritik fiyat/SKU kopya kalıntısı**, 66/100; K13 firma sahibi cevabına bağlı)
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (panel, A-092): 20 varyantta 925 = **21.616,75 TL**, Micro Gold = **27.066,65 TL**; SKU `Medusa Karanlık Güç Kolyesi-925` / `Medusa Karanlık Güç Kolyesi-gold`.
2. ZIP-06: sonra yeni DRAFT_READBACK (fiyat + SKU); all_ok=true → ZIP-05 yeniden QC.
3. ZIP-03 + firma sahibi: gerçek üründe çene-boyun ek yerinde altın/pirinç tonlu aksan var mı? Yoksa 04_web (ve gerekirse 02_studio) setten çıkarılsın veya yalnız o bölge nötrleştirilmiş gerçek foto ile değiştirilsin (Poseidon emsali). Varsa metne doğru ifadeyle eklensin.
4. ZIP-03 (kritik değil): kapak bail'i gerçekteki küçük yivli bail'e uymuyor — sonraki üretimde kontrol maddesi.
5. ZIP-04 (küçük): 'gift for her' → kaynakla ilgili etiket (ör. 'medusa jewelry') veya Samet standardı onaylasın.
