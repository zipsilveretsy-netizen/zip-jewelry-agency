# KONTROL.md — İskelet Bağı Yüzüğü / Skeleton Bond Ring (iskelet-bagi)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-17-0600) · Tarih: 2026-12-17
Yöntem (D-028): Etsy/Chrome/API'ye girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-17T06:44:07+03:00) + `backups/sheet-snapshots/urunler_2026-12-17.xlsx` (satır 144–145) + `00_SOURCE/website_original_tr.md`. Araçlar: `listing_validator.py --ring` (tümü GEÇTİ), `price_match.py iskelet-bagi` (GEÇTİ).
Draft ID: **4642285162** · Not: registry history 07:10:05 "API active doğrulandı; Sheet sarıya boyandı" → ilan QC'den önce yayınlanmış; Etsy canlı durumu bu QC'de kontrol edilmedi.
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Sheet 144 (925 Ayar Gümüş, Y 192.79) / 145 (Mikro Altın Kaplama, Y 229.06); URL /iskelet-bagi = product.json |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | 12-16 snapshot'ta 144 boyasız (üretim anında); 12-17 snapshot'ta sarı = yayın sonrası D-020 boyaması (beklenen) |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de aynı ad/Sheet satırı başka kayıt yok; başlık başka listing.json'da yok. Canlı Etsy taraması D-028 gereği yapılmadı |
| K04 | Ürün adı doğru | GEÇTİ | "Skeleton Bond Ring" (açıklama + kartlar) = İskelet Bağı |
| K05 | Web açıklaması doğru | GEÇTİ | THE STORY site uzun açıklamasının sadık çevirisi |
| K06 | Hikâye (kaynak dışı iddia yok) | GEÇTİ | Ek tarih/mitoloji iddiası yok |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Width 9 mm = Sheet E "9mm"; D/F "-" → yazılmamış |
| K08 ⚑ | Birimler (çift birim yok) | GEÇTİ | validator OK |
| K09 ⚑ | Ağırlık doğru | ONAY BEKLİYOR | İlan 9 g = Sheet G "9 gram" (kurala uygun). Site uzun metin ~14 gr, JSON-LD ~20 gr (ayrıca yükseklik ~10 mm / ~26 mm çelişkili) → kaynaklar çelişiyor, firma sahibi/Samet teyidi gerekli |
| K10 | Drive klasörü doğru | GEÇTİ | DRIVE_FILES.md: IMG_3804–3807 + video IMG_3808; diğer ürünlerle çakışma yok |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15 kafatası bant, kenar çerçeveleri web ile aynı |
| K12 ⚑ | Gerçek video doğru ürün | GEÇTİ | video_etsy.mp4 11.5 sn, 608×1080 h264, kaynak IMG_3808.MOV; readback videos=1 |
| K13 ⚑ | Görseller ürünü doğru temsil | GEÇTİ | 01 AI kapak ↔ 03 gerçek foto yan yana: dolanan kafatası sırası, organik kıvrımlar, düz parlak kenarlar, iç yüzey korunmuş |
| K14 ⚑ | Gravür/semboller korunmuş | GEÇTİ | Ürüne eklenmiş damga/yazı yok. Arka planda kilise haçı dekoru var (ürün üzerinde değil) |
| K15 ⚑ | Etsy YZ görsel kuralları | GEÇTİ | ≥1 düzenlenmemiş gerçek foto (03); açıklamada mockup beyan satırı var |
| K16 | SEO başlığı uygun | GEÇTİ (not) | Ürün İngilizce adı "Skeleton Bond" başlıkta yok (LISTING_PROMPT §3A "ana ad başta") |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 94 karakter |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | readback tags 13 = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | validator OK |
| K20 | Açıklama standardı | GEÇTİ | Tüm bölümler + RING SIZE GUIDE (US menü notu) |
| K21 ⚑ | Materyal doğru | GEÇTİ | "Micro Gold Plated", "micro gold plating over 925"; solid gold yalnız ON REQUEST |
| K22 | Attributes doğru | GEÇTİ | Material multi = Sterling silver + Gold, Gold solidity = Gold plated (D-034 uyumlu); 14k/Solid gold yok |
| K23 | Mağaza bölümü | GEÇTİ | section 61723552 = Gothic Rings = listing.json |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 192.79×2×51,283 = 19.773,70 TL = readback 19773.7 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51,283 = 23.493,77 TL = readback 23493.77; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | Mağaza TL (D-019), kur FX_RATE.json 51,283 (ECB 2026-12-16) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 (yüzük kilidi), tek fiyat/finish |
| K28 ⚑ | Önceki üründen kalıntı yok | GEÇTİ | Metin/kartlarda yalnız Skeleton Bond; 3 ürün arasında aynı dosya (md5) yok |
| K29 | Görsel sırası | GEÇTİ | 01 ChatGPT AI kapak (D-040); 14 + ambalaj = readback images 15 (D-041 son ambalaj; ambalaj dosyası yerelde yok, sayıyla doğrulandı) |
| K30 ⚑ | Taslak kaydı (readback) | GEÇTİ | state draft, all_ok true, 06:44 |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | D-021: yayını Samet elle yapar; registry 07:10 active. APPROVAL_QUEUE'da satır yok |

## Puan: 93/100
Görsel/sadakat 28/30 (13_real ve 14_real neredeyse aynı kare −1; kapak arka planında dinî haç dekoru, kafatası ürünü için tema riski −1) · SEO/içerik 22/25 (başlıkta ürün adı yok −2; "memento mori ring" etiketi kaynakta yok ve mağazadaki Memento Mori ürünleriyle çakışır −1) · Teknik 13/15 (ağırlık/yükseklik kaynak çelişkisi teyitsiz −2) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik KALDI yok). Ağırlık teyidi ONAY BEKLİYOR. İlan zaten aktif.
**Düzeltme önerileri (ZIP-04, Samet onayıyla, canlı ilan):** 1) Firma sahibinden ağırlık teyidi (9 g Sheet ↔ 14/20 g site). 2) İsteğe bağlı: başlığa "Skeleton Bond Ring" eklenmesi, "memento mori ring" yerine kaynakla uyumlu etiket. 3) 14_real yerine farklı açılı gerçek kare.
