# KONTROL.md — Dağ Silueti Yüzük / Mountain Silhouette Ring (dag-silueti-kadin-gumus-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC başlangıç ~19:36 +03)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:22:25+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 192–193, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar (QC koşusu): `price_match.py` GEÇTİ, `listing_validator.py --ring` 0 KALDI; fiyatlar Sheet Y'den ayrıca elle yeniden hesaplandı.
Draft ID: **4647055213** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 192 (H 925 Ayar Gümüş, Y 186.2) / 193 (H Mikro Altın Kaplama, Y 215.87); A = .../dag-silueti-kadin-gumus-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A192/A193 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek ZJ-094; `listings_2026-12-23.json`'da "Mountain" başlıklı ilan yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Mountain Silhouette Ring" (kart 09/20 + açıklama); başlık "Mountain Ring … Silhouette Ring" |
| K05 | Web açıklaması | GEÇTİ | özgürlük/güç/keşif ruhu, ufuk boyunca siluet, kararlılık-dayanıklılık, doğa/kamp/gezgin, oksitli yüzeyde ışık-gölge — sadık |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok; sitedeki "Ömür boyu bakım garantisi" ve "Hazırlık 1–5 iş günü" ilana alınmamış (doğru; CLAUDE.md §4.3) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 11 mm = Sheet E192/E193 "11mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "7 g" = Sheet G "7 gram"; sitede ağırlık yok |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4072–4074 HEIC + IMG_4075.MOV |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited, 13, 14: sol-merkezde yüksek tepe, kademeli inen sırtlar, ince düz arka bant |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 8.0 sn 608×1080; 3. sn karesi aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero (= MOUNTAIN_01_HERO_AI_v1.png) ↔ 02_studio / 03 / 13–14: tepe dizilimi, dövme/fasetli doku, düz parlak bant birebir. Kapakta oksit koyuluğu 02_studio ile uyumlu, ham gerçek fotolarda (03/13/14) yüzey daha açık |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı/taş yok; sahne dağ/kaya/yosun dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada; açıklama sonunda mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ | "Oxidized" kaynakta var ("oksitli gümüş"); "womens silver ring"/"gift for her" kaynakta "kadın" var |
| K17 | Başlık ≤15 kelime | GEÇTİ | 12 kelime / 87 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "silver mountain ring"/"womens silver ring" ≤20 |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam (RING SIZE GUIDE US/TR); RETURNS şablon metni — iade önermiyor (D-050 uyumlu); teslim "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ (not) | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "on request". Not: açıklamada "Pictured in 925 Sterling Silver" var ama 04_web/05_web altın tonlu yüzük gösteriyor (site görseli; mikro altın kaplama olduğu yerelden doğrulanamadı) — gerçek altın beyanı yok |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated (D-034); 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61542697 = "Symbolic Rings" = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 186.20×2×51.462 = 19.164,45 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 215.87×2×51.462 = 22.218,20 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "MOUNTAIN SILHOUETTE RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER `order` = `manifest` (13 dosya); 1. AI kapak, 3. gerçek foto; +ambalaj = readback images 14 (D-041) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 29/30 (kapak oksit tonu ham gerçek fotolardan koyu −1) · SEO/içerik 23/25 ("Pictured in 925 Sterling Silver" ifadesi altın tonlu 04/05 site görselleriyle çelişiyor −1; "adventure ring"/"wanderlust ring" kaynağa ("keşif", "gezgin ruh") dayalı ama yorum düzeyinde −1) · Teknik 14/15 (registry `status` NEW_PRODUCT / `stage` ETSY_DRAFT tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** "Pictured in 925 Sterling Silver" → "Also pictured in Micro Gold Plated" eklemek ya da satırı kaldırmak (ZIP-04); registry status eşitleme (ZIP-00).
