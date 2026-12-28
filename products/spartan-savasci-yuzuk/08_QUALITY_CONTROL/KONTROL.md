# KONTROL.md — Spartan Savaşçı Yüzük / Spartan Warrior Ring (spartan-savasci-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-28-0600) · Tarih: 2026-12-28 (QC ~07:15–07:40 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-28T06:35:38+03:00) + `backups/sheet-snapshots/urunler_2026-12-28.xlsx` (satır 246–247, openpyxl salt okuma) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py spartan-savasci-yuzuk` GEÇTİ (QC ayrıca elle hesapladı).
Draft ID: **4649958804** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 246 (H 925 Ayar Gümüş, Y 215.87) / 247 (H Mikro Altın Kaplama, Y 268.62); A = .../spartan-savasci-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-28 snapshot A–Z dolgusu 00000000/FFEFEFEF; sarı (FFFFFF00) yok |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-120). Benzer adlı ürünler FARKLI: "Spartalı Savaşçı Kurukafa Yüzük" Sheet 190–191 (11.5mm, 14 g, kurukafa tasarım, sarı) ve "Spartalı'nın Mirası Yüzük" 138–139 (10mm, 13 g). `listings_2026-12-28.json` (203 ilan): Spartan ilanları "Skull Ring / Leonidas / Helmet Shield Band" — hiçbiri yüz + altın Korint miğferi değil. Canlı tarama D-028 gereği yapılmadı. Yan not: registry ZJ-093 (kurukafa) NEW_PRODUCT görünüyor ama Sheet sarı ve canlı "Spartan Warrior Skull Ring" var — registry tutarsızlığı (bu ürünü etkilemez) |
| K04 | Ürün adı | GEÇTİ | "Spartan Warrior Ring" (başlık, açıklama, 09/20 kartları) = Spartan Savaşçı Yüzük |
| K05 | Web açıklaması | GEÇTİ | "cesaret, onur, savaşçı ruh… altın tonlu kask… dokulu zemin savaşın izleri" sadık çevrilmiş |
| K06 | Hikâye | GEÇTİ | Kaynakta olmayan iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 26 mm = Sheet E "26mm"; D/F "-" kullanılmamış; site "~25mm/~9mm" kullanılmamış (D-044) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 15 g = Sheet G "15 gram" (site kendi içinde çelişkili ~12/~25 gr — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4330–4333.HEIC + IMG_4334.MOV |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15: gümüş yüz, altın Korint miğferi (burun siperi, yanak siperleri, alında çatlak), tepede ince tırtıllı sorguç, taş/nugget dokulu omuzlar, her yanda altın kılıç; web 02/04/05/06 ile aynı ürün; kurukafa değil |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 = IMG_4334.MOV (15,6 sn) kırpması, 12,0 sn 608×1080; 5. sn karesi aynı yüzük (gerçek çekim) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero (v2) ↔ 03/13/14/15 + web 02: yüz + altın miğfer, burun/yanak siperi oranı, alında çatlak (burun siperinin sağında) + ikinci çatlak, taş dokulu omuz, altın kılıç — birebir. v1 (kurukafa/oklu bant) kullanılmamış. Sapmalar: (a) sorguç kapakta iri boncuklu + belirgin kıvrım/perçin; gerçekte ince tırtıllı kenar ve ince kıl çizgileri (14/15) — abartılı ama aynı form, web 02'den miras; (b) kılıç kapakta kısa, haç benzeri; gerçekte bıçağı gövde boyunca uzanan uzun kılıç. Kritik değil |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Eklenen yazı/damga/taş yok; taş yok (gerçekte de yok) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto (+13/14/15); açıklamada mockup beyan satırı; AI_MOCKUP 1, deneme 2/3 (D-022). Not: web görselleri Freepik "enhance" (02/04/05/06) → ilanda 5 YZ kökenli görsel |
| K16 | SEO başlığı | GEÇTİ | "Spartan Warrior Ring, 925 Sterling Silver Gold Helmet Ring, Ancient Greek Spartan Ring for Men" — "Gold Helmet" görsel/tasarım ifadesi; açıklama "gold-tone / micro gold plated" ile netleştiriyor |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime (sınırda) / 94 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "spartan helmet ring" / "mens statement ring" / "chunky silver ring" (≤19) |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri + RING SIZE GUIDE tam; RETURNS D-050 uyumlu; süreler tahmini |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gümüş varyantı "micro gold plated helmet and swords, as pictured" (dürüst, gerçek fotolarla uyumlu); solid gold yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No |
| K23 | Bölüm | GEÇTİ | 61339250 = Historical Rings (sections.json); diğer Spartan/Leonidas ilanlarıyla aynı bölüm |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 215.87×2×51.604 = 22.279,511 → **22.279,51 TL** = readback 22279.51 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 268.62×2×51.604 = 27.723,733 → **27.723,73 TL** = readback 27723.73; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90; her finish için tek fiyat değeri |
| K28 ⚑ | Kalıntı yok | GEÇTİ | listing/product/card içinde "Zeus/Herakles/Hermes" yok (grep); kartlar "SPARTAN WARRIOR RING"; 11_ring_size genel şablon |
| K29 | Görsel sırası | GEÇTİ (not) | Bilgi kartı düşmesi sorunu dosya düzeyinde giderilmiş: UPLOAD_ORDER 12 dosya (01 AI kapak, 03 gerçek, **09_details ve 11_ring_size dahil**, 20 order_care) + ambalaj (D-041) = readback images 13. Sıra readback'te yok → Etsy'deki gerçek sıra DOĞRULANAMADI (adet tutarlı) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, 8/8 checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 94/100
Görsel/sadakat 27/30 (sorguç abartılı −1; kılıç kısa/haç benzeri −1; 5 YZ kökenli görsel −1) · SEO/içerik 23/25 (başlık 15 kelime sınırda + "for Men" kaynakta yok −1; "a small sword motif" — gerçekte uzun kılıç −1) · Teknik 14/15 (UPLOAD_ORDER notu "AI_MOCKUP yok" eski/çelişkili, manifestte 09/11/20 yok; görsel sırası readback'te yok −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** "a small sword motif on each side" → "a gold-tone sword running along each side" (ZIP-04). Kapak yenilenirse sorguç "ince tırtıllı kenar", kılıç "uzun, gövde boyunca" diye prompta eklensin (ZIP-03). Bu ilan yayına girince Etsy'de ilk 3 görselin 01 kapak / 02 / 03 gerçek, sonda ambalaj olduğu Samet tarafından gözle teyit edilsin (readback sırayı vermiyor). Registry ZJ-093 durumu ZIP-00 tarafından düzeltilsin.
