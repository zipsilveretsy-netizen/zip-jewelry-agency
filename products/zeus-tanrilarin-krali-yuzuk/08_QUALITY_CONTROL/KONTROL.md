# KONTROL.md — Zeus Tanrıların Kralı Yüzük / Zeus, King of the Gods Ring (zeus-tanrilarin-krali-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-28-0600) · Tarih: 2026-12-28
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-28T06:31:39+03:00) + `backups/sheet-snapshots/urunler_2026-12-28.xlsx` (satır 242–243, openpyxl salt okuma, dolgu dahil) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py zeus-tanrilarin-krali-yuzuk` GEÇTİ (QC ayrıca Decimal ile elle hesapladı). Video karesi ffmpeg ile çıkarılıp görsel olarak kontrol edildi.
Draft ID: **4649963367** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 242 (H 925 Ayar Gümüş, Y 288.40) / 243 (H Mikro Altın Kaplama, Y 354.34); A = .../zeus-tanrilarin-krali-yuzuk. (Satır 238–239 "Zeus Kolyesi" ayrı ürün, karışmamış) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-28 snapshot A–Z dolgusu 00000000 / FFEFEFEF (gri), sarı yok |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-118; ZJ-116 zeus-kolyesi = kolye). `listings_2026-12-28.json`: "Greek Gods Ring … Zeus Inspired" (4614245049 / 4640360950) farklı ürün (tanrı portreli bant), Zeus baş yüzüğü yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Zeus, King of the Gods Ring" (açıklama, 09/20 kartları); başlıkta kısaltılmış "Zeus Ring" |
| K05 | Web açıklaması | GEÇTİ | "antik mitolojinin en güçlü figürlerinden birinin enerjisi… sakal dokusu ve altın defne tacı… ilahi otorite ve bilgelikle hükmetme… kudret ve asalet" sadık çevrilmiş |
| K06 | Hikâye | GEÇTİ | Kaynakta olmayan iddia yok ("Koleksiyonunuzun en göz alıcı parçası" cümlesi atlanmış — sorun değil) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 34 mm = Sheet E "34mm"; D/F "-" kullanılmamış; site "~29mm / ~9 mm" kullanılmamış (D-044) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | 24 g = Sheet G "24 gram" (site "~20 gr" — D-044 gereği Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: klasör 1WIT1iA2…, IMG_4340–4344.HEIC + IMG_4345.MOV, sha256 kayıtlı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16: dalgalı saçlı, kıvırcık sakallı Zeus başı; iki dal halinde altın defne çelengi (her yanda bir dal, tepede açık, sapları alt yanda); web 02/04/05 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 11.0 sn, 608×1080, IMG_4345.MOV kırpması; 5. sn karesi = aynı yüzük (altın defne, sakallı baş) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero ↔ 03/13 + web 05: tek baş, önden görünüm, iki defne dalı tepede açıklıkla ayrılıyor, dal başına ~8 yaprak, altın yalnız defnede; saç/sakal kıvrım yapısı ve yüz oranı korunmuş. Kompozisyon web 05 render'ıyla birebir |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürünün yazısı/gravürü yok; kapakta eklenmiş yazı/damga/taş/şimşek motifi yok (arka plandaki şimşek sahnede, üründe değil) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto (+13–16, toplam 5 gerçek); mockup beyan satırı var; filigran yok. Not: 02/04/05 site görselleri dosya adına göre Freepik render → kapakla birlikte 4 YZ kökenli görsel (D-022 ≤3 sayımı yalnız AI_MOCKUP için) |
| K16 | SEO başlığı | GEÇTİ | "Zeus Ring, 925 Sterling Silver Greek God Head Ring, Gold Laurel Wreath Mythology Ring" — "Gold Laurel Wreath" kaynakta ("altın defne tacı") |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 85 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "mens statement ring" 19 |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri tam (validator); RETURNS D-050 uyumlu; süreler tahmini |
| K21 ⚑ | Materyal | GEÇTİ (not) | Gerçek altın beyanı yok; solid gold yalnız "on request". Gümüş varyantta "micro gold plated laurel wreath, as pictured" kaynakla uyumlu (site: "altın defne tacı", "gümüşün asil tonlarıyla birleşen altın detaylar"). Not: Micro Gold Plated varyantının kapsamı (tüm yüzük mü) kaynakta yok — metin genel ifade kullanıyor |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No |
| K23 | Bölüm | GEÇTİ | 61388194 = Mythology Rings (sections.json) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 288.40×2×51.604 = 29.765,1872 → 29.765,19 TL = readback 29765.19 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 354.34×2×51.604 = 36.570,72272 → 36.570,72 TL = readback 36570.72; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "ZEUS, KING OF THE GODS RING"; Herakles/Poseidon vb. ad, başka ölçü/fiyat yok |
| K29 | Görsel sırası | GEÇTİ (not) | 1 AI kapak (D-040) → 02 → 03 gerçek düzenlenmemiş; UPLOAD_ORDER 12 dosya + ambalaj = readback 13; son görsel ambalaj (D-041, registry notu; ambalaj dosyası yerelde yok → görsel olarak DOĞRULANAMADI). UPLOAD_ORDER.json "note" ("AI_MOCKUP yok") manifest ile çelişen eski metin |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 13, videos 1, variants 90, prices) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 28/30 (4 YZ kökenli görsel −1; ambalaj görseli yerelde doğrulanamadı −1) · SEO/içerik 24/25 (Micro Gold Plated varyant kapsamı genel ifade −1) · Teknik 14/15 (UPLOAD_ORDER notu eski −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** ZIP-03: UPLOAD_ORDER.json note alanını güncelle. Firma sahibine (Herakles sorusuyla birlikte) Mikro Altın Kaplama varyantının tüm yüzük mü kaplandığını sor; cevaba göre CHOOSE YOUR FINISH netleştirilebilir (ZIP-04).
