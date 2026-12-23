# KONTROL.md — Görkemli Mühür Yüzük / Majestic Signet Ring (gorkemli-muhur-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC ~19:36 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:29:31+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 198–199, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py gorkemli-muhur-yuzuk` GEÇTİ (QC ayrıca Sheet Y'den elle hesapladı).
Draft ID: **4647059583** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 198 (H 925 Ayar Gümüş, Y 205.98) / 199 (H Mikro Altın Kaplama, Y 255.43); A = .../gorkemli-muhur-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A198/A199 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt; `listings_2026-12-23.json`'da "Majestic"/boş yüzlü mühür yok (diğer signet ilanları figürlü). Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Majestic Signet Ring" (site EN adı "Majestic Seal Ring"; başlık/açıklama/kartlar tutarlı) |
| K05 | Web açıklaması | GEÇTİ | "Güç, zarafet ve tarih", "soyluların, liderlerin ve sanatçıların vazgeçilmezi", "mührü artık sen taşı" sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ (not) | Width 18 mm = Sheet E198/E199 "18mm" (Genişlik sütunu). Not: site "Yükseklik ~18 mm, Kalınlık ~3.50 mm" diyor — 18 mm büyük olasılıkla yüz yüksekliği; kural gereği Sheet esas alındı, doğru. Etiket adı "Width" Sheet sütun adını izliyor |
| K08 ⚑ | Birimler | GEÇTİ | mm / g (validator OK) |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "12 g" = Sheet G "12 gram" (site TR ~11 gr / EN ~15 g çelişkili — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4092, 4094–4096.HEIC + IMG_4097.MOV (folder 1RkwYVQ4…) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03 / 13 / 14 / 15: yastık (cushion) biçimli boş parlak yüz, omuzlarda dokulu zemin üzerinde akantus/kıvrım kabartma |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080 h264 (kaynak IMG_4097.MOV); 4. sn karesi aynı yüzük (boş yüz, akantus omuz), parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (= MAJESTIC_01_HERO_AI_v1.png) ↔ 03/13: yastık yüz oranı, ince çerçeve, omuz kıvrımları + yaprak dalları, kumlu oksit zemin, omuzdan banda incelme korunmuş |
| K14 ⚑ | Gravür/semboller | GEÇTİ | **Yüz BOŞ** — kapakta ve 02/04/05/06/07/08'de yüzde gravür/yazı/monogram/taş YOK. Sahnedeki fleur-de-lis'li mühür damgası ve kitap sırtları dekor; yüzüğe eklenmemiş |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada + 13/14/15 gerçek; açıklama sonunda mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ (not) | "Engraved Scroll Shoulder Signet" — omuz kabartması için kabul edilebilir. Etiket **"engravable signet"** kişiselleştirme/gravür hizmeti çağrıştırıyor; kaynakta böyle bir hizmet yok (ilan da kişiselleştirme sunmuyor). "pinky signet ring" kaynakta yok (18 mm yüzle serçe parmak kullanımı doğrulanmadı). "for Men"/"gift for him": kaynakta cinsiyet yok |
| K17 | Başlık ≤15 kelime | GEÇTİ | 13 kelime / 86 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 19 ("vintage signet ring") |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; RETURNS & CANCELLATIONS iade önermiyor (D-050 uyumlu); süreler "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); gerçek altın yalnız "on request" metni |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated; 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61388624 = "Statement Rings" (sections.json) = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 205.98×2×51.462 = 21.200,29 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 255.43×2×51.462 = 26.289,88 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "MAJESTIC SIGNET RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak (D-040), 3. düzenlenmemiş gerçek foto; 14 dosya + ambalaj = readback images 15 (D-041). UPLOAD_ORDER `order` = `manifest`. 02, 04–08 site görselleri; 04 3B render görünümlü, diğerlerinin gerçek mi YZ mi olduğu yerelden ayırt edilemedi; hiçbirinde filigran/yazı yok |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 93/100
Görsel/sadakat 29/30 (site görsellerinin kaynağı gerçek/YZ ayırt edilemedi −1) · SEO/içerik 21/25 ("engravable signet" — sunulmayan gravür hizmeti çağrışımı −2; "pinky signet ring" doğrulanmamış kullanım −1; "for Men" kaynakta yok −1) · Teknik 13/15 (registry `status` NEW_PRODUCT / `stage` ETSY_DRAFT tutarsız, sku boş −1; Sheet "Genişlik 18mm" ↔ site "Yükseklik ~18 mm" belirsizliği — ilan kurala uygun ama alıcı için "Width" etiketi yanıltıcı olabilir −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok; yüz gravürsüz doğrulandı). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** "engravable signet" → "plain signet ring"/"cushion signet ring"; "pinky signet ring" → "polished signet ring" (ZIP-04; Etsy yazması → kilitle). 18 mm'nin genişlik mi yüz yüksekliği mi olduğu firma sahibine sorulmalı (OPEN_QUESTIONS adayı). Registry `status` eşitleme (ZIP-00).
