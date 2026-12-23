# KONTROL.md — Koi Balığı Japon Yüzük / Japanese Koi Fish Ring (koi-baligi-japon-kadin-gumus-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC ~19:36 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:30:22+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 200–201, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py koi-baligi-japon-kadin-gumus-yuzuk` GEÇTİ (QC ayrıca Sheet Y'den elle hesapladı).
Draft ID: **4647060127** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 200 (H 925 Ayar Gümüş, Y 196.09) / 201 (H Mikro Altın Kaplama, Y 235.65); A = .../koi-baligi-japon-kadin-gumus-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A200/A201 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt. Aktif "Dragon and Koi Fish Ring" ayrı ürün (ejderha-ve-koi-baligi-yuzuk, Sheet 15–16, farklı URL); bu ilan ejderhasız koi + dalga bandı. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | Başlık "Koi Fish Ring", açıklama + kartlar "Japanese Koi Fish Ring" — tutarlı |
| K05 | Web açıklaması | GEÇTİ | "sabır, kararlılık, dönüşüm", "akıntıya karşı yüzerek güce ulaşan", "içsel güç, özgürlük, yaşam yolculuğu", "Uzak Doğu estetiği" sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok. Sitedeki "Hazırlık 1–5 iş günü" ve "Ömür boyu bakım garantisi" ilana TAŞINMAMIŞ (doğru; kural 3 + uydurma/garanti yok) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 9.5 mm = Sheet E200/E201 "9.5mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g (validator OK) |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "10 g" = Sheet G "10 gram"; sitede ağırlık yok |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4098–4101.HEIC + IMG_4102.MOV (folder 1QLjPKBc…) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03 / 13 / 14 / 15: pullu koi kabartmaları, girdaplı dalga süslemeleri, iki kenarda parlak ray, oksit zemin, panel ucu |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080 h264 (kaynak IMG_4102.MOV); 4. sn karesi aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (= KOI_01_HERO_AI_v1.png) ↔ 03/13: pullu koi gövdeleri ve yüzgeçleri, girdaplı dalgalar, üst/alt parlak raylar, düz iç yüzey korunmuş; koi sayısı/yerleşimi gerçek bantla uyumlu |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı/taş yok; sahnedeki akçaağaç yaprakları, taş fener, köprü dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada + 13/14/15 gerçek; açıklama sonunda mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ | "Oxidized Japanese Koi Wave Band Ring" kaynakla uyumlu; "womens silver ring"/"gift for her" kaynakta "kadın yüzük" ile destekli; "carp ring" koi = sazan, doğru |
| K17 | Başlık ≤15 kelime | GEÇTİ (not) | 14 kelime / 84 karakter; "Koi" başlıkta 3 kez (Koi Fish, Koi Wave, Koi Jewelry) — tekrar |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 ("womens silver ring") |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; RETURNS & CANCELLATIONS iade önermiyor (D-050 uyumlu); süreler "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); gerçek altın yalnız "on request" metni |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated; 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61755321 = "Animal Rings" (sections.json) = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.462 = 20.182,37 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 235.65×2×51.462 = 24.254,04 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "JAPANESE KOI FISH RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak (D-040), 3. düzenlenmemiş gerçek foto; 12 dosya + ambalaj = readback images 13 (D-041). UPLOAD_ORDER `order` = `manifest`. 02, 04–06 site görselleri — gerçek mi YZ mi yerelden ayırt edilemedi; filigran/yazı yok |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 97/100
Görsel/sadakat 29/30 (site görsellerinin kaynağı gerçek/YZ ayırt edilemedi −1) · SEO/içerik 24/25 (başlıkta "Koi" üçlü tekrarı −1) · Teknik 14/15 (registry `status` NEW_PRODUCT / `stage` ETSY_DRAFT tutarsız, sku boş −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** başlıktaki "Koi Jewelry" yerine örn. "Wave Ring for Women" (ZIP-04; Etsy yazması → kilitle); registry `status` eşitleme (ZIP-00).
