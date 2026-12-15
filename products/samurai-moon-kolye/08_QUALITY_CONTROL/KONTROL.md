# KONTROL.md — Samurai Moon Kolye / Samurai Moon Necklace (samurai-moon-kolye)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (p5 yerel paket) + ZIP-06 (kopya doldurma `--into`) · Tarih: 2026-12-15
Etsy: Draft [4640966272](https://www.etsy.com/your/shops/me/listing-editor/edit/4640966272) (Samet'in açtığı kolye kopyası; kaynak "Kuru Kafa Zırhlı Kolye") · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 19:55:11)
Puan: **76/100** (görsel 29/30 · SEO 24/25 · teknik 13/15 · fiyat/varyant 5/20 · taslak/politika 5/10) · Sonuç: **KRİTİK FAIL → REVISION (K24, K25, K28, K30)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 134–135: C Samurai Moon Kolye-925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 134–135 hücre stilleri: dolgu yok / EFEFEF gri (sarı değil); registry sheet_yellow=false |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 19:26:11 API kontrolü (aktif 76 / taslak 12), SKU eşleşmesi yok |
| K04 | Ürün adı | GEÇTİ | Samurai Moon Necklace = site EN adı |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md` ile uyumlu (gece/samuray kararlılığı, ay huzuru/çelik keskinliği) |
| K06 | Hikâye | GEÇTİ | Kaynakta olmayan iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ (not) | Width 27 mm / Height 29 mm = Sheet E/F134. F sütunu "(cm)" tanımlı ama "29mm" yazılmış → 29 mm (fotoğraf oranıyla tutarlı). Site "~30 mm" |
| K08 ⚑ | Birim | GEÇTİ | Yalnız mm; validator |
| K09 ⚑ | Ağırlık | GEÇTİ (not) | approx. 7 g = Sheet G134. **Site ~10 g** (fark %30) → firma sahibine teyit sorusu önerilir; kural gereği Sheet |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: IMG_3766–3768 + IMG_3769.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | `07_FINAL_ETSY_IMAGES/03_real_unedited.jpg`: aynı hilal + samuray madalyonu |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 (9,3 sn, IMG_3769'dan); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ (−1) | 01_hero (AI) ↔ 02_studio (web) ↔ 03 gerçek yan yana: kabuk dokulu açık hilal, sorguçlu miğferli zırhlı samuray (yan profil), kuşaktan çapraz geçen kılıç, solda 3 sarmal bulut kümesi, sağda sarmal çiçek, nervürlü kulp — birebir. AI'da kılıç ucu hilalin dışına biraz fazla taşıyor (gerçekte de hafif taşıyor), zincir buğday tipi |
| K14 ⚑ | Gravür/sembol | GEÇTİ | Eklenmiş yazı/damga yok; sakura/ay sahne dekoru, ürün üzerinde değil |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03/13/14 düzenlenmemiş gerçek foto; açıklama sonunda mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 89 karakter; readback başlığı = listing.json birebir |
| K17 | ≤15 kelime | GEÇTİ | 13 kelime |
| K18 ⚑ | 13 etiket | GEÇTİ | readback 13 tag = listing.json birebir (sıra dahil) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator; en uzun "japanese necklace" 17 |
| K20 | Açıklama standardı | GEÇTİ (−1) | Kolye şablonu bölümleri tam. "katana pendant" etiketi kaynakta yok (görselden kılıç) — kabul edilebilir. Readback açıklamayı okumuyor → taslaktaki metin doğrudan doğrulanamadı (IB-008) |
| K21 ⚑ | Materyal | GEÇTİ | "micro gold plating over 925 sterling silver"; gerçek altın yalnız "SOLID GOLD ON REQUEST" |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Spinner=No + Gold solidity=Gold plated; Solid/14k kalıntısı yok |
| K23 | Bölüm | GEÇTİ | 61559495 = Symbolic Necklaces (`operations/etsy_api/templates/sections.json`) = listing.json |
| K24 ⚑ | 925 fiyatı | **KALDI** | Readback 19.745,00 TL (kaynak "Kuru Kafa Zırhlı" ilanından kalma). Doğrusu **19.085,50 TL** = 186,20 × 2 × 51,25 (Sheet Y134); price_match GEÇTİ (hesap doğru, taslak yanlış). Readback (19:55:11) sonrası elle girişe dair kayıt yok (registry, logs/runs, reports, ETSY_API_LOG, APPROVAL_QUEUE tarandı; bulunmadı) |
| K25 ⚑ | Mikro altın fiyatı | **KALDI** | Readback 23.796,00 TL (kalıntı). Doğrusu **22.464,93 TL** = 219,17 × 2 × 51,25 (Y135) |
| K26 ⚑ | Para birimi | GEÇTİ | TL (mağaza para birimi; önceki partilerle aynı uygulama) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants=20 = 2 zincir × 5 boy × 2 materyal (necklace_inventory şablonu) |
| K28 ⚑ | Kalıntı | **KALDI** | Başlık/tag/bölüm/attribute temiz; görsel 14 = UPLOAD_ORDER 13 + ambalaj; listing.json'da Skull/Armored Skull/Vestal yok ("armored samurai" ürünün kendi tanımı). **SKU "Kuru Kafa Zırhlı Kolye"** kaynaktan kaldı (TASK-01 raporu Ek) → Samurai Moon Kolye-925 / -gold olmalı. Fiyat da kalıntı (K24/K25) |
| K29 | Görsel sırası | GEÇTİ (not) | UPLOAD_ORDER: 01 AI kapak, 02 stüdyo, 03 gerçek, …, 20 kart, ambalaj son (araç ekler). Readback sırayı vermiyor; sayı tutuyor |
| K30 ⚑ | Taslak kaydı + readback | **KALDI** | state=draft ✔, başlık/tag/bölüm/görsel/video/varyant ✔; checks.prices=false, all_ok=false; elle girişten sonra readback yok |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Revizyon sonrası |

**Sonuç:** REVISION_REQUIRED (kritik FAIL: fiyat + kalıntı SKU)
**Neden checks.prices=false:** 3 varyasyonlu kolye envanteri API ile yazılamıyor (PUT inventory 409, Q-53); fiyat ve SKU kopyalanan ilandan kaldı. Hesap doğru, taslaktaki değer yanlış.
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (Etsy paneli, 20 varyant): 925 Sterling Silver = **19.085,50 TL**, Micro Gold Plated = **22.464,93 TL**; SKU "Samurai Moon Kolye-925" / "Samurai Moon Kolye-gold". Yapı değişmez.
2. ZIP-06: elle girişten sonra yeni readback (prices + mümkünse SKU) → ZIP-05 K24/K25/K28/K30 yeniden kontrol.
3. ZIP-02 / firma sahibi (kritik değil): ağırlık 7 g (Sheet) ↔ ~10 g (site) teyidi; F sütunu birim yazımı.
