# KONTROL.md — Ejderha Motifli Zincir Bileklik / Dragon Motif Chain Bracelet (ejderha-motifli-zincir-bileklik)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC başlangıç ~19:36 +03)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:20:32+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 188–189, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar (QC koşusu): `price_match.py` GEÇTİ, `listing_validator.py` (bileklik, --ring yok) 0 KALDI; fiyatlar Sheet Y'den ayrıca elle yeniden hesaplandı.
Draft ID: **4647045966** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 188 (H 925 Ayar Gümüş, Y 453.26) / 189 (H Mikro Altın Kaplama, Y 575.25); A = .../ejderha-motifli-zincir-bileklik = product.json website_url |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A188/A189 dolgu yok (komşu 186–187 sarı); registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek ZJ-092; `operations/analytics/listings_2026-12-23.json`'da "Dragon ... Bracelet" ilan yok (mevcut ejderhalar yüzük/kolye). Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Dragon Motif Chain Bracelet" (site EN adı) = kart 09/20 + açıklama; başlıkta "Dragon Chain Bracelet" |
| K05 | Web açıklaması | GEÇTİ (not) | güç, cesaret, mistik güç, ustalıkla işlenmiş figürler, günlük/özel gün, hediye — sadık. "protective spirit" kaynakta yok (küçük ekleme) |
| K06 | Hikâye | GEÇTİ | Tarih/mitoloji uydurması yok; sitedeki "hypoallergenic/alerji yapmayan" iddiası ilana alınmamış (doğru) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 7.5 mm = Sheet E188/E189 "7.5mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim (validator OK) |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "40 g" = Sheet G "40 gram" (site "~40 gr" ile de aynı) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4060–4063, 4066 HEIC + IMG_4064.MOV (klasör 1t107r71…) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited, 13–16: iki ejderha başı, sargılı S-kanca, Yunan meander desenli geniş halkalar + düz yuvarlak ara halkalar |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080; 3. sn karesi aynı bileklik, eldiven/parke zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (= DRAGON_01_HERO_AI_v1.png) ↔ 02_studio / 03 / 13–16: iki karşılıklı ejderha başı (boynuz, bıyık kıvrımı, açık ağız), sarmal tel sargılı S-kanca, meander desenli halka + düz halka dizilimi korunmuş |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı/taş yok; sahnedeki aslan heykeli, tütsü, mum dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada; açıklama sonunda mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ (not) | "for Men" / "mens bracelet" / "gift for him" kaynakta cinsiyet yok (fotolarda erkek model var); "Rolo Link" görselle uyumlu |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 90 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "silver link bracelet"/"heavy chain bracelet" 20 |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam; BRACELET LENGTH 17–23 cm (D-044); RETURNS metni bileklik uyarlaması (diğer bileklik ilanlarıyla aynı) — iade önermiyor (D-050 uyumlu); teslim "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); gerçek altın yalnız "on request"; "Pictured in 925 Sterling Silver" doğru (tüm görseller gümüş) |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated (D-034); 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61973228 = "Gothic Bracelets" (`operations/etsy_api/templates/sections.json`) = listing.json + registry etsy.section |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 453.26×2×51.462 = 46.651,33 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 575.25×2×51.462 = 59.207,03 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22, FX_RATE fetched 16:53, <36 sa) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 14 = 7 boy (17–23 cm, D-039/D-044) × 2 materyal |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "DRAGON MOTIF CHAIN BRACELET"; 21_bracelet_size 17–23 cm; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER `order` = `manifest` sırası (13 dosya); 1. AI kapak (D-040), 3. gerçek foto; +ambalaj = readback images 14 (D-041) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 29/30 (02/04–06 site görselleri; gerçek foto mu düzenlenmiş/AI mı yerelden ayırt edilemedi −1) · SEO/içerik 23/25 ("protective spirit" kaynak dışı −1; "for Men"/"mens bracelet" kaynakta cinsiyet yok −1) · Teknik 14/15 (registry `status` NEW_PRODUCT, `stage` ETSY_DRAFT, history son kayıt SOURCE_COLLECTION — tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** THE STORY'den "protective spirit" çıkarılabilir (ZIP-04); registry `status`/history'yi ETSY_DRAFT'a eşitlemek (ZIP-00).
