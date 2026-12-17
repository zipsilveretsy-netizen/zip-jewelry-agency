# KONTROL.md — Memento Mori Kolyesi / Memento Mori Necklace (memento-mori-kolyesi)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan (parti 2026-12-17-0600) · Hazırlayan(lar): ZIP-00 (ZIP-TASK-01 yerel paket) + ZIP-06 (kopya doldurma `--into`) · Tarih: 2026-12-17 (QC 07:34)
Etsy: Draft [4642295564](https://www.etsy.com/your/shops/me/listing-editor/edit/4642295564) (Samet'in Samurai Moon kolye kopyası, Q-53) · Mod: D-028 (Etsy/Chrome/API'ye girilmedi; yerel paket + `DRAFT_READBACK.json` 2026-12-17T07:07:00)
Puan: **76/100** (görsel 29/30 · SEO 24/25 · teknik 13/15 · fiyat/varyant 5/20 · taslak/politika 5/10) · Sonuç: **FAIL → REVISION_REQUIRED (kritik: K24, K25, K28, K30)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-17.xlsx` satır 150–151: B "Memento Mori Kolyesi", C -925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama. Not: C150 hücresinin sonunda satır sonu karakteri var ("Memento Mori Kolyesi-925\n") — yalnız raporlandı |
| K02 ⚑ | Sarı değil | GEÇTİ | Registry `sheet_yellow: false`; ürün Draft, Active değil |
| K03 ⚑ | Mükerrer yok | GEÇTİ | ZIP-TASK-01 raporu satır 25: etsy_draft.py API Active+Draft başlık/SKU kontrolü, eşleşme yok. Kopya ID 4642295564 yalnız bu ürüne atanmış |
| K04 | Ürün adı | GEÇTİ | Memento Mori Necklace = Memento Mori Kolyesi (site JSON-LD name) |
| K05 | Web açıklaması | GEÇTİ | Yarım yüz/yarım iskelet, çember — `00_SOURCE/website_original_tr.md` ile uyumlu; menderes/kum saati/kemer yazısı görsel incelemeden (02_studio + 03 gerçek foto ile doğrulandı) |
| K06 | Hikâye | GEÇTİ | THE STORY = site TR metninin çevirisi; kaynakta olmayan iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 27 mm (E150), Height 27 mm (F150 "27mm"; sütun cm tanımlı ama değer mm — mm kullanıldı, doğru) |
| K08 ⚑ | Birimler | GEÇTİ | Yalnız mm; çift birim yok. Zincir uzunluğu cm+in standart şablon metni |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 10 g = G150 "10 gram". Site ~10–11 gr; Sheet esas alındı (LISTING_PROMPT §2) |
| K10 | Drive klasörü | GEÇTİ | 1egQx01-UAIlV8dMvIPtdtABcUDQC7QRf; IMG_3820/3822/3823.HEIC + IMG_3826.MOV (DRIVE_FILES.md) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited.jpg: aynı kemer + "Memento Mori" yazısı, menderes, yarım yüz/kafatası, yivli halka; kurt kuyruğu zincir |
| K12 ⚑ | Gerçek video | GEÇTİ | 03_REAL_VIDEO/IMG_3826.MOV → video_etsy.mp4 (12 sn); readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil ediyor | GEÇTİ | 01_hero (AI_MOCKUP) ↔ 02_studio ↔ 03 gerçek foto yan yana: disk + menderes bordür, yatay çubuklu kemer, halka + üç yivli bail geometrisi aynı |
| K14 ⚑ | Gravür/semboller korunmuş | GEÇTİ | "Memento Mori" gotik yazı harf harf aynı (M-e-m-e-n-t-o M-o-r-i, aynı blackletter), kemerin solundaki iki küçük nokta da korunmuş; yarım yüz sol / kafatası sağ yönü doğru; eklenmiş damga/yazı yok |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto var; açıklama sonunda mockup ifşa cümlesi var; AI_MOCKUP 1 adet (≤3). Not: site görselleri dosya adı "gemini-generated-…" (02/04) — sitedeki haliyle kullanıldı, YZ olabilir; ifşa cümlesi bunu da kapsıyor (−1 puan) |
| K16 | SEO başlığı | GEÇTİ | "Memento Mori Necklace, 925 Sterling Silver Half Face Half Skull Pendant, Hourglass Medallion" |
| K17 | ≤15 kelime / ≤140 kr | GEÇTİ | 13 kelime, 92 karakter (listing_validator) |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | 13, mükerrer yok; readback tags = listing.json ile aynı |
| K19 ⚑ | ≤20 karakter | GEÇTİ | En uzun "memento mori pendant" = 20 |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam (validator K20 GEÇTİ); üretim 1–3 / kargo 3–5 "estimates, not guarantees" |
| K21 ⚑ | Materyal (Micro Gold ≠ gold) | GEÇTİ | "Micro gold plating over 925 sterling silver"; solid gold yalnız "on request" metni |
| K22 | Attributes | GEÇTİ | Readback: Material Sterling silver + Gold, **Gold solidity = Gold plated** (DECISIONS satır 253 kuralı); Solid/14k/18k yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61559495 = Symbolic Necklaces (Samurai Moon ile aynı bölüm; readback checks.section=true) |
| K24 ⚑ | 925 fiyatı | **KALDI** | Readback **19.085,00 TL** = Samurai Moon fiyatı (registry ZJ-065: 19.085,50). Doğrusu **20.112,17 TL** = Y150 196,09 × 2 × 51,283 (bağımsız hesap + price_match GEÇTİ). Fark −1.027,17 TL |
| K25 ⚑ | Mikro altın fiyatı | **KALDI** | Readback **22.464,00 TL** = Samurai Moon (22.464,93). Doğrusu **24.170,70 TL** = Y151 235,66 × 2 × 51,283. Fark −1.706,70 TL |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019); kur 51,283 FX_RATE 2026-12-17 06:13 — 36 sa sınırı 2026-12-18 18:13 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | Readback variants=20 (kolye şablonu: zincir tipi 2 × uzunluk 5 × materyal 2); yapı değişmemiş |
| K28 ⚑ | Kalıntı | **KALDI** | Başlık/tag/açıklama/görsel temiz ("samurai"/"moon" yok). **Fiyat + SKU kaynak ilandan kaldı**: ZIP-TASK-01 raporu Ek "kopyada şu an Samurai Moon değerleri ve SKU 'Samurai Moon'"; registry ZJ-073 etsy.note aynı. Panel girişine dair kanıt yok (ETSY_API_LOG ve git'te 07:07 readback sonrası bu ID için kayıt yok; commit 4808e2e "fiyat/SKU panelden" = yapılacak iş notu, yapıldı kanıtı değil) |
| K29 | Görsel sırası | GEÇTİ (not) | UPLOAD_ORDER: 01 hero (AI) … 20 order_care; readback images=11 = 10 + ambalaj (D-041). Readback sıra bilgisi vermiyor → 1. kapak / son ambalaj Etsy'de ayrıca doğrulanamadı |
| K30 ⚑ | Taslak kaydı + readback | **KALDI** | state=draft ✔, ama `all_ok=false` (checks.prices=false); fiyat/SKU girişinden sonra yeni readback yok |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Revizyon bitmeden APPROVAL_QUEUE'ya gönderilmez |

**Sonuç:** REVISION_REQUIRED (kritik FAIL: fiyat/varyant + kalıntı)
**Puan kırılımı gerekçesi:** görsel −1 (site görselleri YZ şüpheli adla) · SEO −1 (readback açıklamayı okumuyor, IB-008) · teknik −2 (görsel sırası readback'te yok; Sheet C150 satır sonu, F sütunu birim hatası) · fiyat/varyant 5/20 (yalnız varyant yapısı doğru) · taslak/politika 5/10 (draft kayıtlı, all_ok=false).
**Geri gönderilen departman ve düzeltmeler:**
1. Samet (Etsy paneli, elle — 20 varyantın tümü): 925 Sterling Silver = **20.112,17 TL**, Micro Gold Plated = **24.170,70 TL**; SKU = **Memento Mori Kolyesi** (registry `sku_manual`; Sheet C: -925 / -gold). Yapı/stok/görünürlük değişmez. 2026-12-18 18:13'ten sonra girilecekse önce fx_rate.py + price_match.py yeniden.
2. ZIP-06: giriş sonrası salt okuma API readback (fiyat + SKU dahil) → DRAFT_READBACK.json güncelle; ZIP-05 K24/K25/K28/K30'u yeniden kontrol eder.
3. ZIP-00: registry ZJ-073 — üst `status` READY_FOR_DRAFT ama taslak var (ETSY_DRAFT olmalı; status/stage alanları ters); son history kaydında `by`/`status` alanı yok (yalnız `event`).
