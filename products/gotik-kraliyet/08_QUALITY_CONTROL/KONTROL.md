# KONTROL.md — Gotik Kraliyet Yüzüğü / Gothic Royal Ring (gotik-kraliyet)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan: ZIP-00 (ZIP-TASK-01 ek üretim, parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC ~19:20–19:40 +03)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:31:09+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 202–203, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar (QC kendisi koştu): `price_match.py gotik-kraliyet` GEÇTİ; `listing_validator.py --ring` 8/8 GEÇTİ (not: cp1254 konsolda `≤` karakterinde çöküyor, `PYTHONIOENCODING=utf-8` ile koşuldu).
Draft ID: **4647060709** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 202 (H 925 Ayar Gümüş, Y 205.98) / 203 (H Mikro Altın Kaplama, Y 255.43); A = .../gotik-kraliyet |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | Snapshot A202/A203 dolgu yok (A208–209 sarı = Benedictus); registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek ZJ-099; `operations/analytics/listings_2026-12-23.json`'da "Gothic Royal" başlıklı ilan yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Gothic Royal Ring" = site EN adı; kart 09/20 "GOTHIC ROYAL RING" |
| K05 | Web açıklaması | GEÇTİ (not) | Kıvrımlar, karanlık/asil şıklık, gotik-barok birleşimi sadık çeviri. Site metni taşı "siyah" diyor; tüm gerçek fotolarda (03/13/14, refs) taş açıkça **koyu mavi** — ilan fotoya uyuyor, site metni hatalı olabilir (bilgi) |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 19 mm = Sheet E202/E203 "19mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "12 g" = Sheet G "12 gram" (site "~12 gr" ile de aynı) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4103–4105.HEIC + IMG_4106.MOV, klasör 1yL6-ItR… |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited / 13 / 14: yuvarlak fasetli koyu mavi taş, top uçlu tırnaklar, barok kıvrımlar, sütun detaylı omuzlar; ZIP kutusu önünde eldivenle |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 8.0 sn 608×1080 (kaynak IMG_4106.MOV 3840×2160, 11.9 sn); 4. sn karesi: aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (GOTHIC_01_HERO_AI_v1) ↔ refs/ref1–3: tek büyük yuvarlak mavi taş, top uçlu tırnaklar, C/S kıvrımlar, oluklu sütunlar, spiral filigran dolgu ve açık işçilik korunmuş. Mum ışığı metale sıcak/şampanya ton veriyor (altın gibi algılanma riski düşük, −1) |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenmiş damga/yazı/taş yok; vitray, mum, kadife sahne dekoru |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada; açıklama sonunda mockup beyan satırı |
| K16 | SEO başlığı | **KALDI** | Başlık "…, Dark Blue **Cubic Zirconia**" — **D-025 ihlali** (Samet: "açıklamada belirtebilirsin ama isim de geçmesin"; başlıkta taş adı geçmez, "Blue Stone" gibi genel ifade kalabilir) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 13 kelime / 84 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "vintage style ring" 18 |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; CZ yalnız "cubic zirconia", "zircon" yok, doğal taş iddiası yok; RETURNS metni iade önermiyor (D-050 uyumlu); teslim "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "SOLID GOLD ON REQUEST" bloğunda |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated (D-034); Solid/14k yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61723552 = "Gothic Rings" (`operations/etsy_api/templates/sections.json`) = listing.json |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 205.98×2×51.462 = 21.200,29 TL = readback = price_match |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 255.43×2×51.462 = 26.289,88 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (`operations/FX_RATE.json`, ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "GOTHIC ROYAL RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak (D-040), 3. gerçek foto; 12 dosya + ambalaj = readback images 13 (D-041); UPLOAD_ORDER order = manifest sırası |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 90/100
Görsel/sadakat 29/30 (kapakta sıcak ışık tonu −1) · SEO/içerik 19/25 (D-025 başlıkta taş adı −5; "victorian ring" kaynakta yok −1) · Teknik 14/15 (registry `status` NEW_PRODUCT, `stage` ETSY_DRAFT, history yalnız SOURCE_COLLECTION — tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 8/10 (Samet kararı D-025'e aykırı içerik −2)

**Sonuç: REVISION** — Puan eşikte (90) ve Etsy-kritik hata yok, ancak başlık Samet'in tarihli kararı D-025'i açıkça ihlal ediyor; QC bu ihlal düzeltilmeden ürünü "yayına hazır" saymaz. Koordinatör D-025'i kritik saymazsa puan kuralı gereği READY_FOR_APPROVAL'a çevrilebilir — karar Samet/ZIP-00'da.
**Düzeltme (ZIP-04, taslak düzenlemesi Etsy yazması gerektirir, kilitle):** başlık örn. "Gothic Royal Ring, 925 Sterling Silver Baroque Scroll Ring, Dark Blue Stone Statement Ring" (taş adı yalnız açıklamada kalır). İsteğe bağlı: "victorian ring" → "baroque style ring"; registry status/history eşitleme (ZIP-00). Bilgi: site metni taşı "siyah" yazıyor, ürün mavi — site metninin düzeltilmesi firma sahibine sorulabilir.
