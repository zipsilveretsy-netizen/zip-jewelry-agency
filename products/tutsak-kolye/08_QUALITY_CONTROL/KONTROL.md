# KONTROL.md — Tutsak Kolye / Captive Necklace (tutsak-kolye)
Kontrol eden: ZIP-05 (ZIP-TASK-02, parti extra-2026-12-26-p7, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (paket), ZIP-06 (kopya taslak --into) · Tarih: 2026-12-26
Yöntem (D-028): Etsy/Chrome/API/Sheets/Drive'a girilmedi. Kaynak: yerel paket, `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:26:49+03:00), Sheet snapshot `backups/sheet-snapshots/urunler_2026-12-26.xlsx`, `operations/FX_RATE.json` (USD/TRY 51.604, ECB 24.12).
Listing ID: 4648975166 (draft) · Puan: Görsel 28/30 · SEO 23/25 · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **69/100** · **FAIL (kritik: fiyat)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot satır 214 (H=925 Ayar Gümüş, C=Tutsak Kolye-925, Y=202.68) ve 215 (H=Mikro Altın Kaplama, C=Tutsak Kolye-gold, Y=248.84); A=https://zipjewelrydesign.com/tutsak-kolye |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | Snapshot stil: 214–215 dolgu yok / FFEFEFEF (gri), FFFFFF00 değil |
| K03 ⚑ | Etsy mükerrer ürün kontrolü yapıldı (canlı + taslak) | GEÇTİ | PRODUCT_REGISTRY'de tek kayıt (ZJ-104); başka products/ klasöründe "tutsak/captive" yok. Canlı Etsy taraması D-028 gereği QC'de yapılmadı |
| K04 | Ürün adı doğru | GEÇTİ | Tutsak → "Captive Necklace" (card.json, 09_details kartı) |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | 00_SOURCE/website_original_tr.md ile hikâye uyumlu |
| K06 | Ürün hikâyesi doğru (kaynakta olmayan iddia yok) | GEÇTİ | "trace caught inside time… symbol of a weight that is carried" kaynakla aynı; "quiet, thought-provoking meaning" yorum düzeyinde |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=20mm, F=33mm ↔ açıklama 20 mm / 33 mm, 09_details aynı. Not: F sütunu "cm" başlıklı ama değer "33mm" (data_issues kayıtlı) |
| K08 ⚑ | Ölçü birimleri doğru (çift birim yok) | GEÇTİ | Yalnız mm; zincir uzunlukları cm (in) standart metin |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet G=11 gram ↔ "approx. 11 g" (site ~11 gr ile de aynı) |
| K10 | Google Drive klasörü doğru | GEÇTİ | DRIVE_FILES.md klasör 1ZIpi37…; IMG_4290–4293 + IMG_4294.MOV (registry drive.folder_id aynı) |
| K11 ⚑ | Gerçek ürün fotoğrafları doğru ürüne ait | GEÇTİ | 03_real_unedited, 13_real görsel incelendi: oval dokulu pandantif, sağ üstte ızgaralı yuvarlak pencere, düz halka — web görselleriyle aynı ürün |
| K12 ⚑ | Gerçek ürün videosu doğru ürüne ait | GEÇTİ | video_etsy.mp4 (7.4 sn) kaynak IMG_4294.MOV (Drive); readback videos=1. Kare içeriği QC'de açılmadı → kaynak zinciriyle doğrulandı |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | GEÇTİ | 01_hero (AI_MOCKUP, TUTSAK_01_HERO_AI_v1) gerçek foto ile yan yana: oval form, pencere konumu (sağ üst), ızgara (#), alt kenardaki çukurlar, halka korunmuş. Yüzey dokusu birebir değil (AI yeniden üretimi) — kabul edilebilir |
| K14 ⚑ | Gravür ve semboller korunmuş | GEÇTİ | Gravür/yazı yok; ızgaralı pencere hero'da mevcut. Eklenmiş yazı/damga yok. 04_web ("ZIP 925" damgalı site AI görseli) doğru biçimde hariç tutulmuş (UPLOAD_ORDER.excluded) |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun (ETSY_POLICY.md) | GEÇTİ | ≥1 düzenlenmemiş gerçek foto (03, 13, 14, 15); açıklama sonunda dijital mockup beyanı var. Not: 02_studio sitenin "gemini-generated" dosyasından — manifestte WEBSITE_IMAGE olarak etiketli, fiilen AI görseli (ızgara çapraz örgü gibi görünüyor, gerçekte # ızgara). Küçük sapma |
| K16 | SEO başlığı uygun | GEÇTİ | Ürün adı başta, materyal, ayırt edici detay; taş adı yok (D-025) |
| K17 | Başlık ≤15 kelime | GEÇTİ | listing_validator: 14 kelime / 99 karakter |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | Readback 13 etiket = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | listing_validator OK; mükerrer yok |
| K20 | Açıklama marka standardına uygun | GEÇTİ | Bölümler tam (validator K20 OK); D-050 uyumlu iade metni; üretim/kargo "estimate, not guarantee" |
| K21 ⚑ | Materyal bilgileri doğru (Micro Gold ≠ gold) | GEÇTİ | "micro gold plating over 925 sterling silver"; solid gold yalnız "on request" metni |
| K22 | Etsy Attributes doğru | GEÇTİ | Readback: Material multi = Sterling silver + Gold, Gold solidity = Gold plated (önceki QC'lerde kabul edilen standart; gerçek altın beyanı yok), Spinner = No. Kopya şablondan ek attribute kalıntısı görünmüyor |
| K23 | Mağaza bölümü doğru | GEÇTİ | shop_section_id 61559495 = Symbolic Necklaces (readback checks.section=true) |
| K24 ⚑ | 925 Ayar Gümüş fiyatı doğru | **KALDI** | Beklenen Y×2×51.604 = 202.68×2×51.604 = **20.918,20 TL** (price_match). Readback **19.147,00 TL** (tam sayı) → ≈ Y 185,52 $; bu ürünün değil. Şablon ilandan kalıntı (Samurai Moon 186,20 $ eski kurla ≈ aynı oran). checks.prices=false |
| K25 ⚑ | Mikro Altın Kaplama fiyatı doğru | **KALDI** | Beklenen 248.84×2×51.604 = **25.682,28 TL**; readback **22.538,00 TL** → ≈ Y 218,37 $. Kopya kalıntısı. Keskin Balta taslağıyla birebir aynı fiyatlar |
| K26 ⚑ | Para birimi doğru (USD) | GEÇTİ | Mağaza para birimi TL (D-019); hesap USD Y × kur ile yapılmış — yöntem doğru, girilen değer yanlış (K24/K25) |
| K27 ⚑ | Varyant yapısı bozulmamış (önce/sonra) | GEÇTİ (kısmi) | Readback variants=20 = 2 materyal × 2 zincir × 5 uzunluk (kolye standardı, 15 kolye readback'i ile aynı). Readback her materyal için tek fiyat değeri listeliyor (tüm varyantlarda tek fiyat). variation_before/after dosyası yok → yapı yalnız sayıyla doğrulandı |
| K28 ⚑ | Önceki üründen kalan içerik yok | **KALDI** | Fiyat şablondan kalmış (K24/K25). SKU readback'te yok → **DOĞRULANAMADI**; geçmiş kopyalarda (A-033, A-041) SKU da kalmıştı, aynı risk. Başlık/etiket/bölüm/görsel/video yenilenmiş (readback). Zincir uzunluğu metni standart |
| K29 | Görsel sıralaması doğru | GEÇTİ | UPLOAD_ORDER 10 görsel + ambalaj (D-041) = readback images=11; 1. AI kapak (D-040), 3. düzenlenmemiş gerçek foto. Not: registry history "16 görsel" yazıyor — yanlış, gerçek 11 |
| K30 ⚑ | Etsy taslağı kaydedildi ve yeniden açılarak doğrulandı | **KALDI** | state=draft ama all_ok=false (prices=false). registry price_manual=true ("Samet elle girer") — elle girişten sonra yeni readback yok (LESSONS 2026-12-14: elle giriş ancak yeni readback ile kapanır) |
| K31 ⚑ | Yayın onayı alındı (APPROVAL_QUEUE ID) | UYGULANAMAZ | QC FAIL → yayın onayı satırı açılmamalı |

**Sonuç:** REVISION_REQUIRED (QC: **FAIL — kritik fiyat/kopya kalıntısı**, 69/100)
**Geri gönderilen departman ve düzeltmeler:**
1. ZIP-06 / Samet (panel, Q-53 API 409): 20 varyantın tamamında 925 Sterling Silver = **20.918,20 TL**, Micro Gold Plated = **25.682,28 TL** girilsin (kur 51.604; kur yenilenirse price_match yeniden çalıştırılsın).
2. SKU'lar: 925 → `Tutsak Kolye-925`, Micro Gold → `Tutsak Kolye-gold` (H sütununa göre) kontrol edilip girilsin.
3. Giriş sonrası yeni DRAFT_READBACK (prices + SKU alanı dahil) alınsın; all_ok=true olmadan READY_FOR_APPROVAL yok.
4. (Küçük) Registry history'deki "16 görsel" ifadesi düzeltilsin (gerçek 11).
