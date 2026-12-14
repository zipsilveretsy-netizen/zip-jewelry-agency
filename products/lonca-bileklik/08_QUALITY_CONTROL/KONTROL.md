# KONTROL.md — Lonca Bileklik / Guild Bracelet (lonca-bileklik)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (ek p4) + ZIP-06 (API taslak) · Tarih: 2026-12-14
Etsy: Draft [4640096319](https://www.etsy.com/your/shops/me/listing-editor/edit/4640096319) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:27:24)
Puan: **91/100** (görsel 24/30 · SEO 24/25 · teknik 14/15 · fiyat/varyant 20/20 · taslak/politika 9/10) · Sonuç: **GEÇTİ → READY_FOR_APPROVAL (A-032; yayından önce kilit/kopça notu)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-14.xlsx` satır 120–121: B "Lonca Bileklik", C Lonca Bileklik-925 / -gold, H 925 Ayar Gümüş / Mikro Altın Kaplama |
| K02 ⚑ | Sarı değil | GEÇTİ | Registry ETSY_DRAFT; Active değil |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 17:55 API kontrolü (64 aktif, taslak/inaktif 0, başlık/SKU eşleşmesi yok) |
| K04 | Ürün adı | GEÇTİ | Guild Bracelet = Lonca |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md` ile içerik uyumlu |
| K06 | Hikâye | GEÇTİ | "mastery proven not with words… quiet but heavy" kaynağın çevirisi; ek iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 9.5 mm = Sheet E120. Yükseklik Sheet'te "-" → ilanda yok (doğru). Boy 17–23 cm (D-044) |
| K08 ⚑ | Birim | GEÇTİ | validator; çift birim yok |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 25 g = Sheet G120 (site JSON-LD ~40 g çelişkisi; Sheet esas, D-044) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES` IMG_3685–3687 + `03_REAL_VIDEO/IMG_3688.MOV` |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited / 13_real / 14_real: aynı oyma oval halkalar |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4; readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ (not, −6) | 01 HERO (AI v1) ↔ 03/13 gerçek: oval açık işli halkalar, gotik kıvrım (scroll) oymaları, merkezde nokta kümesi, oksitli girintiler — sadık. **Fark:** AI kapak (ve web render 02_studio) düz dikdörtgen kutu kilit gösteriyor; Drive gerçek fotoğrafında (03_real_unedited) **istakoz (lobster) kilit + üzerinde Malta/fleur haç rozeti** var. Kapak, rozetli kilidi göstermiyor. Halka ölçeği AI'da biraz daha dolgun |
| K14 ⚑ | Gravür/sembol | GEÇTİ (not) | Halka oymaları korunmuş; eklenmiş yazı/damga yok. Kilit rozetindeki haç sembolü kapakta yok (K13 notu) |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | Düzenlenmemiş gerçek foto 03 + 13 + 14; açıklama sonunda mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 98 karakter, anahtar kelimeler öne alınmış |
| K17 | ≤15 kelime | GEÇTİ | 14 kelime (validator) |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | Bileklik şablonu bölümleri tam; BRACELET LENGTH 17–23 cm; üretim/kargo "estimate, not guarantee" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Gold solidity = Gold plated (D-034); kalıntı yok |
| K23 | Bölüm | GEÇTİ | Gothic Bracelets (61973228, `operations/etsy_api/templates/sections.json`) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | Readback 34.602,62 TL = 337,87 × 2 × 51,207 (Sheet Y120, H=925 Ayar Gümüş); price_match GEÇTİ |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | Readback 44.732,39 TL = 436,78 × 2 × 51,207 (Sheet Y121, H=Mikro Altın Kaplama) |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 14 = 7 boy (17–23 cm) × 2 materyal (D-039/D-044); gümüş < altın |
| K28 ⚑ | Kalıntı | GEÇTİ (not) | API ile sıfırdan taslak (kopya değil); başlık/tag/attribute temiz. SKU readback'te yok (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 12 + ambalaj = 13 = readback images 13; 01 AI kapak, 21 boy kartı ambalajdan önce, son ambalaj (D-040/D-041) |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok=true (18:27:24) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | A-032 (APPROVAL_QUEUE satırı koordinatörce açılacak) |

**Sonuç:** READY_FOR_APPROVAL (READY_FOR_DRAFT kriterleri karşılandı; K31 onay bekliyor)
**Geri gönderilen departman ve düzeltmeler (kritik değil, öneri):**
1. ZIP-03 / firma sahibi: üretilen bilekliğin kilidi hangisi? Gerçek foto = istakoz kilit + haç rozeti; kapak ve web render = kutu kilit. Gerçek ürün rozetli ise kapağın kilit bölgesi referans olarak 03_real_unedited ile yenilenmesi önerilir.
2. Samet yayından önce editörde SKU'ların "Lonca Bileklik-925 / -gold" olduğuna bir bakış (readback SKU okumuyor).
