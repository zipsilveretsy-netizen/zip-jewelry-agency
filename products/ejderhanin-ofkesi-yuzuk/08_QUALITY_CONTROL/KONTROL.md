# KONTROL.md — Ejderhanın Öfkesi Yüzük / Dragon's Fury Ring (ejderhanin-ofkesi-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2027-01-01-0600; registry history 06:24–06:41) · Tarih: 2027-01-01
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2027-01-01T06:25:47+03:00) + `backups/sheet-snapshots/urunler_2027-01-01.xlsx` (satır 256–257, openpyxl salt okuma, dolgu + data_only) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.838, ECB 2026-12-31, alındı 06:13:33). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py ejderhanin-ofkesi-yuzuk` GEÇTİ (QC ayrıca Decimal ile elle hesapladı). Gerçek fotolar HEIC ile korelasyon (4/4 = 1.0), web görselleri 01_WEBSITE_IMAGES ile korelasyon (6/6 = 1.0), video ffmpeg ile 1/3/5/7,5. sn kareleri çıkarılıp görsel kontrol edildi.
Draft ID: **4652973789** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 256 (H 925 Ayar Gümüş, Y 199.38) / 257 (H Mikro Altın Kaplama, Y 245.54); A = .../ejderhanin-ofkesi-yuzuk; SKU Ejderhanın Öfkesi Yüzük-925 / -gold = product.json (ZJ-126) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 2027-01-01 snapshot satır 256–257 A–Z dolgu FFEFEFEF / yok; FFFFFF00 yok. Registry sheet_yellow false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-126). Diğer ejderha kayıtları: ZJ-033 Ejderha Yüzüğü (4637866971, pullu gövde + kırmızı taş), ZJ-110 Ejderha Derisi (4649019041, katmanlı pul bant), ZJ-111 Ejderha Pulu (4649014522), ZJ-044 Taşlı, ZJ-006 Ejderha ve Koi (4614258465, 10MM/12 g; alt-text'e göre ejderha + pullu koi balığı, iç bantta çiçek deseni), ZJ-015/066/092 kolye/bileklik. 02_studio ile ZJ-033/ZJ-110 02_studio yan yana: farklı tasarımlar. Bu üründe koi/pul/taş yok → mükerrer DEĞİL. `operations/analytics/listings_2027-01-01.json` (215) içinde "Fury" yok. ZJ-006'nın yerel görseli yok (yalnız alt-text); canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Dragon's Fury Ring" = "Ejderhanın Öfkesi" çevirisi (site EN adı None); 09/20 kartları "DRAGON'S FURY RING" |
| K05 | Web açıklaması | GEÇTİ | "Mitolojik çağların en kudretli varlığı parmağınızda uyanıyor… Gücün, bilgeliğin ve koruyuculuğun evrensel sembolü…" THE STORY'de sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı tarih/kültür iddiası yok (ejderha Doğu/Çin/Japon diye nitelenmemiş) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 10 mm = Sheet E "10mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim (validator çift birim yok) |
| K09 ⚑ | Ağırlık | GEÇTİ (not) | approx. 11 g = Sheet G "11 gram"; 09_details kartı 11 g. **Not:** site "~13.5 gr" diyor — Sheet kullanılmış (LISTING_PROMPT §2, doğru); çelişki firma sahibine sorulabilir |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: klasör 1gOkscE8…, IMG_4440–4443.HEIC + IMG_4444.MOV, sha256 kayıtlı; registry drive.folder_id aynı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15 = IMG_4440…4443 (korelasyon 1.0, düzenlenmemiş; siyah eldiven, Balat arnavut kaldırımı). Ağzı açık ejderha başı, boynuz, yele, iki kenar ray — web 02/04–08 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 8,5 sn, 608×1080 h264, kaynak IMG_4444.MOV (8,7 sn); 1/3/5/7,5. sn kareleri = aynı bant yüzük (ejderha rölyefi + ray) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ 02_studio (-7.webp) + gerçek 03/13: iki parlak kenar rayı, açık çene + diş dizisi, geriye kıvrık boynuzlar, bıyık/yele, oksitli noktalı zemin, düz parlak iç yüzey birebir; bant oranı korunmuş. Küçük sapma: alt bölümdeki kıvrım/yele süsleri ve üst kuyruk kıvrımları AI tarafından hafifçe yeniden yorumlanmış (geometri/sembol değişmemiş). Not: site görselleri 04/05/06 (el/kutu sahneleri) AI üretimi olabilir — firma kaynağı, "WEBSITE_IMAGE" olarak etiketli; açık "gemini-generated" 2 dosya zaten dışlanmış |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Kapakta eklenmiş yazı, damga, logo, taş yok; ürünün kendisinde de yazı/taş yok |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–15, toplam 4 gerçek); açıklamada mockup beyan satırı var; filigran yok; AI_MOCKUP yalnız 01 (D-040) |
| K16 | SEO başlığı | GEÇTİ (not) | "Dragon's Fury Ring, 925 Sterling Silver Dragon Band Ring, Oxidized Mythology Dragon Ring for Men" — ad başta. "Dragon" ×3, "Ring" ×3 tekrar (sınırda). Readback'te `&#39;` = API'nin HTML kodlaması (aynı durum canlı Knight's Oath / Explorer's Seal ilanlarında; sorun değil) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime (sınırda) / 96 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "oxidized silver ring" / "sterling silver ring" 20 |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri tam (validator, RING SIZE GUIDE dahil); RETURNS D-050 uyumlu; süreler "estimates, not guarantees"; TR→US tablosu 11_ring_size kartıyla tutarlı |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / "micro gold plating over 925 sterling silver"; solid gold yalnız "on request"; gerçek altın beyanı yok (validator riskli ifade yok) |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No (önceki onaylı ilanlarla aynı kalıp) |
| K23 | Bölüm | GEÇTİ | 61388194 = Mythology Rings (`operations/etsy_api/templates/sections.json`); diğer ejderha yüzükleriyle (ZJ-033/110/111) aynı bölüm; readback section check true |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 199.38×2×51.838 = 20.670,92088 → 20.670,92 TL = readback 20670.92 = registry |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 245.54×2×51.838 = 25.456,60504 → 25.456,61 TL = readback 25456.61 = registry; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.838 (ECB 2026-12-31, alındı 2027-01-01 06:13, <36 sa) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 (2 finish × 45 beden, kilit yapısı) |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Paket JSON/MD dosyalarında Kıpçak/Kipchak (aynı parti), Archangel/Başmelek, Koi, scale/skin vb. yok; kartlar "DRAGON'S FURY RING", 10 mm / 11 g; çeviri dosyası (operations/translations/work/4652973789.json, 10 dil) başlıkları yalnız Drachenzorn / Furia del Drago vb., kalıntı araması 0 |
| K29 | Görsel sırası | GEÇTİ (not) | 01 AI kapak (D-040) → 02 web → 03 gerçek düzenlenmemiş → 04–08 web → 09 detay → 11 ölçü → 13–15 gerçek → 20 bakım → ambalaj (D-041). UPLOAD_ORDER 14 + ambalaj = readback images 15. Etsy'deki **son sıra** readback'te tutulmuyor (yalnız sayı); UPLOAD_ORDER manifest 09/11/20 kartlarını ve ambalajı listelemiyor |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 15, videos 1, variants 90, prices, section, tags_13, title) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 29/30 (kapakta alt yele/kıvrım süsleri ve üst kuyruk kıvrımları hafif yeniden yorumlanmış −1) · SEO/içerik 23/25 ("gothic dragon ring" etiketi kaynakta yok, tasarım bıyıklı/yeleli klasik ejderha −1; başlık 15 kelime sınırında, "Dragon"/"Ring" üçer kez −1) · Teknik 14/15 (UPLOAD_ORDER manifest kartları/ambalajı listelemiyor; ambalajın son sırada olduğu readback'te doğrulanmıyor −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL — ≥90, kritik maddelerde KALDI yok. (Registry etiketi: READY_FOR_APPROVAL; şablondaki READY_FOR_DRAFT aşaması taslak zaten kayıtlı olduğundan geçildi.)
**Düzeltme önerileri (yayını engellemez):**
1. Samet → firma sahibi (öneri): ağırlık Sheet'te 11 g, sitede ~13,5 g — hangisi doğru? İlan Sheet'e göre (11 g) doğru hazırlanmış; Sheet değişirse ilan ve 09 kartı güncellenir.
2. ZIP-04 (isteğe bağlı): "gothic dragon ring" → kaynakla örtüşen yeni bir etiket (ör. "dragon head ring" / "fierce dragon ring"); başlıktaki tekrar azaltılabilir (ör. "...Dragon Band, Oxidized Mythology Ring for Men").
3. ZIP-06 (süreç): UPLOAD_ORDER manifestine kartlar + ambalaj eklenmeli; readback'e görsel sırası (en azından son görsel) yazılmalı (önceki QC'de de aynı not — tekrar eden bulgu).
