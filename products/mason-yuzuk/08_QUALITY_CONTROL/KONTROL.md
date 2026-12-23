# KONTROL.md — Mason Yüzük / Masonic Ring (mason-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan: ZIP-00 (ZIP-TASK-01 ek üretim, parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC ~19:20–19:40 +03)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:32:04+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 204–205, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar (QC kendisi koştu): `price_match.py mason-yuzuk` GEÇTİ; `listing_validator.py --ring` 8/8 GEÇTİ.
Draft ID: **4647061185** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 204 (H 925 Ayar Gümüş, Y 205.98) / 205 (H Mikro Altın Kaplama, Y 255.43); A = .../mason-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | Snapshot A204/A205 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek ZJ-100; `listings_2026-12-23.json`'da Masonic/Mason/Freemason/Square and Compass başlıklı ilan yok. Canlı tarama yapılmadı (D-028) |
| K04 | Ürün adı | GEÇTİ | "Masonic Ring" (site EN "Mason Ring"; kart 09/20 "MASONIC RING") |
| K05 | Web açıklaması | GEÇTİ | "Traditional Masonic symbolism … square and compass … loyalty, integrity, moral values … philosophy of life" sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok; loca/kurum üyeliği, "official", "Grand Lodge", resmi onay iddiası yok (tarama: listing.json) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 19 mm = Sheet E204/E205 "19mm"; D/F "-" kullanılmamış. Bilgi: site "Yükseklik ~15 mm, Kalınlık ~4 mm" diyor — LISTING_PROMPT §2 gereği yalnız Sheet kullanılmış (doğru) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ (not) | İlan + 09_details "12 g" = Sheet G "12 gram". Site "~10 gr" diyor; ayrıca Sheet 204–205'in ölçü+maliyet sütunları 202–203 (Gotik) ile birebir aynı — kopya olabilir, firma sahibine sorulmalı (ilan hatası değil) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4107–4110.HEIC + IMG_4111.MOV, klasör 18ztfZF3… = registry drive.folder_id |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited / 13 / 14 / 15: gönye-pergel + G, pergel tepesinde haç madalyonu, omuzlarda cross pattée + yaprak kıvrımları |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080 (kaynak IMG_4111.MOV 3840×2160, 12.5 sn); 4. sn karesi aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (MASONIC_01_HERO_AI_v1) ↔ refs/ref1–3: G harfi biçimi, pergel bacaklarındaki kıvrım gravürü, gönyenin ölçek çentikleri, haç madalyonu, omuz haçları ve kıvrımlar, düz iç bant korunmuş. 04–07 site görselleri 3D render görünümünde (gerçek foto değil; beyan satırı kapsıyor, −1) |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenmiş damga/yazı yok; dama zemin, pergel, mimari çizim sahne dekoru (ürün üzerinde değil) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada; mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ (not) | "Masonic Ring, … Square and Compass G Ring, Freemason Signet for Men" — taş/altın ifadesi yok; "for Men" kaynakta yok (−1) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 85 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "square and compass" / "mens masonic ring" 18/17 |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; RETURNS metni D-050 uyumlu; teslim tahmini; "engraving" ifadesi döküm kabartma/gravür görünümü için kullanılmış (tag "engraved ring", −1 küçük) |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Sterling silver + Gold, Gold solidity = Gold plated (D-034); Gemstone None |
| K23 | Bölüm | GEÇTİ | shop_section_id 61542697 = "Symbolic Rings" = listing.json |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 205.98×2×51.462 = 21.200,29 TL = readback = price_match |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 255.43×2×51.462 = 26.289,88 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (FX_RATE.json, ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09/20 kartları "MASONIC RING"; başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak, 3. gerçek foto; 14 dosya + ambalaj = readback images 15 (D-041) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Etsy politika / IP değerlendirmesi (gönye-pergel + G)
- Gönye-pergel ve G, yaygın kullanılan kardeşlik örgütü amblemidir; ilan kurum bağlılığı, resmi/lisanslı ürün, loca onayı ya da "Grand Lodge" ifadesi **içermiyor** — sembolü tasarım motifi olarak tanımlıyor (kaynak metinle uyumlu).
- Bazı ülkelerde bazı localar amblem varyantlarını tescil etmiş olabilir; bu amblem için geçerli bir tescil/şikâyet riski yerelden **doğrulanamadı**. Risk düşük–orta; "Freemason" kelimesi başlık+3 etikette geçiyor. Kritik sayılmadı (−1).

## Puan: 95/100
Görsel/sadakat 29/30 (04–07 render görünümlü site görselleri −1) · SEO/içerik 23/25 ("for Men"/"mens" kaynakta yok −1; "engraved ring" döküm kabartma için −1) · Teknik 14/15 (registry status NEW_PRODUCT / stage ETSY_DRAFT / history tek satır — tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 9/10 (amblem IP riski, tescil durumu doğrulanamadı −1)

**Sonuç: READY_FOR_APPROVAL** (kritik hata yok). Samet elle yayınlar (D-021).
**Öneriler (isteğe bağlı):** IP riskini azaltmak için Samet isterse başlıkta "Freemason" yerine "Masonic Symbol" kullanılabilir (ZIP-04); Sheet 204–205 ölçü/ağırlık (19 mm, 12 g) sitenin "~10 gr, ~15 mm"si ile çelişiyor ve Gotik satırlarıyla birebir aynı → firma sahibine teyit sorusu (ZIP-00); registry status eşitleme.
