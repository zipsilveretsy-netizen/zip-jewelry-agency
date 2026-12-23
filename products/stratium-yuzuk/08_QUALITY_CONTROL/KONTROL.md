# KONTROL.md — Stratium Yüzük / Stratium Ring (stratium-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC ~19:36 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:24:00+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 196–197, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py stratium-yuzuk` GEÇTİ (QC ayrıca Sheet Y'den elle hesapladı).
Draft ID: **4647056251** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 196 (H 925 Ayar Gümüş, Y 196.09) / 197 (H Mikro Altın Kaplama, Y 235.65); A = .../stratium-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A196/A197 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek stratium kaydı; `operations/analytics/listings_2026-12-23.json`'da "Stratium" yok. Benzer temalı "Wind and Flowers Ring" (ruzgar-ve-cicekler-yuzugu) gerçek fotosu ile kıyaslandı: farklı tasarım (dalga + kiraz çiçeği, ray yok). Aynı partideki Dağ Silueti de farklı (heykelsi dağ). Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Stratium Ring" (başlık, açıklama, 09/20 kartlar) |
| K05 | Web açıklaması | GEÇTİ | "çiçeklerin zarafeti ve dağların dingin gücü", "zarif çiçek motiflerini çevreleyen dağ siluetleri", "doğanın döngüsü" sadık çeviri. Sitenin JSON-LD'sindeki "Tengri yüzüğü" kalıntısı ilana TAŞINMAMIŞ (doğru) |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 8 mm = Sheet E196/E197 "8mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g (validator OK) |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "10 g" = Sheet G "10 gram" (site "~7 gr" — kural gereği Sheet esas, LISTING_PROMPT §2) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4082–4085.HEIC + IMG_4086.MOV (folder 1z0OmB5V…) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited / 13 / 14 / 15: çiçekli dallar + dağ siluetleri, iki kenarda çift parlak ray, koyu oksit zemin, panel ucu yuvarlatılmış |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080 h264 (kaynak IMG_4086.MOV); 4. sn karesi aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero (= STRATIUM_01_HERO_AI_v1.png) ↔ 03/13/14/15: 5 yapraklı göbekli çiçekler, dallar, dokulu dağ zirveleri, çift ray, düz iç yüzey korunmuş. Not: kapak kompozisyonu simetrik (ortada 4 çiçek, iki yanda dağ) — site görseli `wmremove-transformed-8.webp` ile aynı düzen; gerçek yüzükte uzun gövdeli asimetrik dal baskın. Motif seti aynı, sadakat kabul edilebilir |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı/taş yok; sahnedeki kiraz çiçekleri/dağ manzarası dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada + 13/14/15 gerçek; açıklama sonunda mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ (not) | "Oxidized Floral Branch and Mountain Band" kaynakla uyumlu. Etiket "engraved band ring": yüzük döküm kabartma, "engraved" teknik olarak tam doğru değil; "unisex ring"/"mens silver ring" kaynakta cinsiyet belirtilmemiş |
| K17 | Başlık ≤15 kelime | GEÇTİ | 12 kelime / 80 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 ("womens silver ring", "engraved band ring") |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; RETURNS & CANCELLATIONS iade önermiyor (D-050 uyumlu); süreler "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); gerçek altın yalnız "SOLID GOLD ON REQUEST" metni |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated; 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61542697 = "Symbolic Rings" (sections.json) = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.462 = 20.182,37 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 235.65×2×51.462 = 24.254,04 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 (kilit yapısı) |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "STRATIUM RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ (not) | 1. AI kapak (D-040), 3. düzenlenmemiş gerçek foto; 10 dosya + ambalaj = readback images 11 (D-041). UPLOAD_ORDER `order` = `manifest` sırası. **02_studio.jpg sağ alt köşede Google Gemini "✦" filigranı var** (site görseli `ultra-realistic-luxury-jewelry-hero-…webp`, SOURCE_URLS'de possibly_ai). Site görselleri 02 ve 04 YZ üretimi görünüyor |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 92/100
Görsel/sadakat 26/30 (02_studio'da üçüncü taraf YZ aracı filigranı −3; kapak kompozisyonu gerçek asimetrik dal düzeni yerine YZ site görselinin simetrik düzenini izliyor −1) · SEO/içerik 23/25 ("engraved band ring" — kabartma döküm −1; "unisex/mens silver ring" kaynakta cinsiyet yok −1) · Teknik 14/15 (registry `status` NEW_PRODUCT, `stage` ETSY_DRAFT — tutarsız; sku boş −1) · Fiyat/varyant 20/20 · Taslak/politika 9/10 (ilan görselinde başka markanın filigranı −1)

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (yayından önce güçlü öneri):** 02_studio.jpg'yi Gemini filigranı kırpılmış/temizlenmiş sürümle değiştirmek veya taslaktan çıkarmak (ZIP-06; taslak görsel değişikliği Etsy yazması → kilitle). İsteğe bağlı: "engraved band ring" → "floral band ring" türevi / "relief band ring" (ZIP-04); registry `status` eşitleme (ZIP-00).
