# KONTROL.md — Herakles Yüzük / Heracles Ring (herakles-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-28-0600) · Tarih: 2026-12-28
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-28T06:30:14+03:00) + `backups/sheet-snapshots/urunler_2026-12-28.xlsx` (satır 240–241, openpyxl salt okuma, dolgu dahil) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py herakles-yuzuk` GEÇTİ (QC ayrıca Decimal ile elle hesapladı). Video karesi ffmpeg ile çıkarılıp görsel olarak kontrol edildi.
Draft ID: **4649956384** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 240 (H 925 Ayar Gümüş, Y 301.59) / 241 (H Mikro Altın Kaplama, Y 380.72); A = .../herakles-yuzuk; SKU Herakles Yüzük-925 / -gold |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-28 snapshot A–Z dolgusu 00000000 / FFEFEFEF (gri), sarı yok |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-117); `listings_2026-12-28.json` (203 ilan) içinde Heracles/Herakles/Hercules yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Heracles Ring" (başlık, açıklama, 09/20 kartları); site metni de "Heracles" yazımını kullanıyor |
| K05 | Web açıklaması | GEÇTİ | "Tanrıların en kudretlisi değil, insanların en cesuru… mücadele, güç ve azmin simgesi… ölümlü bir bedende tanrısal iradenin yankısı" birebir çevrilmiş |
| K06 | Hikâye | GEÇTİ | Kaynakta olmayan iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 31 mm = Sheet E "31mm"; D/F "-" kullanılmamış; site "~26mm yükseklik / ~9 mm" kullanılmamış (D-044) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | 20 g = Sheet G "20 gram" (site uzun metin "~20 gr" ile de uyumlu) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: klasör 1ObDrziF…, IMG_4346–4351.HEIC + IMG_4352.MOV, sha256 kayıtlı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16/17: miğferli sakallı baş, miğferde merkez rozet + kıvrım (scroll) süsleri, her iki yanda altın dişli çark + iki çekiç-başı blok; web 02/04/05 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080, IMG_4352.MOV kırpması; 5. sn karesi = aynı yüzük (dişli + bloklar, miğfer) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ 03/13/16 + web 04: tek baş, miğfer + kıvrım süsleri, izleyici solunda dişli + 2 blok, sağda bloklar; kompozisyon web 04 render'ıyla birebir. Not: kapak (ve site render'ları) altın blokları gerçek fotolardakinden iri/külçe gibi gösteriyor; gerçek üründe bunlar sapı dişlinin içinden geçen küçük çekiç başları (14/15). Miğfer tepesindeki merkez rozet kapakta belirsiz. Geometri/figür sayısı değişmemiş |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürünün yazısı/gravürü yok; kapakta eklenmiş yazı/damga/taş yok; taş yok = gerçek |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto (+13–17, toplam 6 gerçek); açıklamada mockup beyan satırı var; filigran yok. Not: 02/04/05 site görselleri dosya adına göre Freepik "realistic studio render" → kapakla birlikte 4 YZ kökenli görsel (D-022 ≤3 sayımı yalnız AI_MOCKUP için) |
| K16 | SEO başlığı | GEÇTİ | "Heracles Ring, 925 Sterling Silver Greek Hero Head Ring with Gold Accents, Mythology Ring" |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 89 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "mens statement ring" 19 |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri tam (validator); RETURNS D-050 uyumlu; süreler "estimates, not guarantees" |
| K21 ⚑ | Materyal | ONAY BEKLİYOR | Gerçek altın beyanı yok; solid gold yalnız "on request". **Kaynak çelişkisi:** site "Yüzük üzerindeki aksesuarlar **altın seçeneğinde** gümüş üzerine kaplama yapılmaktadır" diyor → aksesuarların yalnız Mikro Altın seçeneğinde kaplandığı okunabilir. İlan ise 925 Sterling Silver varyantının "micro gold plated accents, as pictured" ile geldiğini söylüyor; Micro Gold Plated varyantının kapsamı (tüm yüzük mü, yalnız aksesuar mı) belirsiz. Doğrulanmadan iki varyantın içeriği yanlış olabilir |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No |
| K23 | Bölüm | GEÇTİ | 61388194 = Mythology Rings (`operations/etsy_api/templates/sections.json`) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 301.59×2×51.604 = 31.126,50072 → 31.126,50 TL = readback 31126.5 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 380.72×2×51.604 = 39.293,34976 → 39.293,35 TL = readback 39293.35; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "HERACLES RING"; başka figür adı (Zeus/Poseidon vb.), başka ölçü/fiyat yok |
| K29 | Görsel sırası | GEÇTİ (not) | 1 AI kapak (D-040) → 02 → 03 gerçek düzenlenmemiş; UPLOAD_ORDER 13 dosya + ambalaj = readback 14; son görsel ambalaj (D-041, registry notu; ambalaj dosyası yerelde yok → görsel olarak DOĞRULANAMADI). UPLOAD_ORDER.json "note" alanı ("AI_MOCKUP yok") manifest ile çelişen eski metin. 17_real'de altın bloklarda ve miğferde güçlü kırmızı/turuncu yansıma (emaye gibi görünebilir) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 14, videos 1, variants 90, prices) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 91/100
Görsel/sadakat 27/30 (kapakta altın blok oranı gerçek çekiç başlarından iri −1; 4 YZ kökenli görsel −1; ambalaj görseli yerelde doğrulanamadı + 17_real renk yansıması −1) · SEO/içerik 22/25 ("greek god ring" etiketi kaynakla çelişiyor — site "tanrıların en kudretlisi değil, insanların en cesuru" diyor −2; çekiç motifi "block-shaped accents" diye eksik anlatılmış −1) · Teknik 14/15 (UPLOAD_ORDER notu eski −1) · Fiyat/varyant 20/20 · Taslak/politika 8/10 (K21 varyant içeriği kaynakla doğrulanmamış −2)

**Sonuç:** REVISION_REQUIRED — puan ≥90 ama kritik K21 (materyal/varyant içeriği) doğrulanmadı; doğrulanmamış kritik iddia varken "kritik hata yok" denemez. FAIL değil: ilan gerçek fotoğraflarla tutarlı, yalnız varyant kapsamı teyit bekliyor.
**Geri gönderilen departman ve düzeltmeler:**
1. ZIP-01 / Samet → firma sahibi: "925 Gümüş" siparişinde altın aksesuarlar (dişli + çekiçler) kaplamalı mı geliyor, yoksa tamamen gümüş mü? "Mikro Altın Kaplama" seçeneği tüm yüzük mü, yalnız aksesuar mı? Cevap "gümüş varyant da altın aksanlı" ise metin değişmeden READY_FOR_APPROVAL'a alınabilir; değilse ZIP-04 CHOOSE YOUR FINISH + başlıktaki "with Gold Accents" düzeltilmeli (taslakta, Samet onayıyla).
2. ZIP-04 (isteğe bağlı): "greek god ring" → "demigod ring" / "greek warrior ring"; DETAILS'te "wheel and block accents" → "a gear wheel crossed by two hammers on each side" (gerçek foto 14/15).
3. ZIP-03 (isteğe bağlı): UPLOAD_ORDER.json note alanını güncelle.
