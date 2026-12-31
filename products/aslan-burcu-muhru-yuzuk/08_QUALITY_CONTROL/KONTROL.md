# KONTROL.md — Aslan Burcu Mührü Yüzük / Leo Zodiac Signet Ring (aslan-burcu-muhru-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-31-0600; registry history 06:25–06:58) · Tarih: 2026-12-31
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-31T06:27:50+03:00) + `backups/sheet-snapshots/urunler_2026-12-31.xlsx` (satır 248–249, openpyxl salt okuma, dolgu + data_only değerleri) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.702, ECB 2026-12-30). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py aslan-burcu-muhru-yuzuk` GEÇTİ (QC ayrıca Decimal ile elle hesapladı). Gerçek fotolar HEIC ile korelasyon (4/4 = 1.0), web görselleri 01_WEBSITE_IMAGES ile korelasyon (6/6 = 1.0), video ffmpeg ile 1/4/7/10. sn kareleri çıkarılıp görsel kontrol edildi.
Draft ID: **4652316416** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 248 (H 925 Ayar Gümüş, Y 209.27) / 249 (H Mikro Altın Kaplama, Y 262.02); A = .../aslan-burcu-muhru-yuzuk-925-ayar-gumus; SKU Aslan Burcu Mührü Yüzük-925 / -gold = product.json |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-31 snapshot A–Z dolgusu yok / FFEFEFEF (gri); FFFFFF00 yok (bir üst satır 246–247 Spartan sarı — karışma yok). Registry sheet_yellow false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-122). `listings_2026-12-31.json` (215) içinde zodiac/Leo/astrology başlıklı ilan yok — mağazanın ilk burç yüzükleri bu partide (Aslan/Yay/Oğlak ayrı Sheet satırları 248/250/252). Benzer aslan ilanları farklı ürün: "Lion Head Signet Ring" (ZJ-007, Sheet 17–18, 15 mm/14 g, aslan başı barok) ve "Saint Mark Lion Ring" (ZJ-032, Sheet 68–69, kanatlı aslan). Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Leo Zodiac Signet Ring" (Aslan Burcu Mührü; site EN çevirisi yok — "Leo" = Aslan burcu doğru); 09/20 kartları "LEO ZODIAC SIGNET RING" |
| K05 | Web açıklaması | GEÇTİ | "Bu sadece bir burç yüzüğü değil. Sahneye çıkmaktan çekinmeyenlerin sembolü… kendi ışığını saklamayanlar… Fark edilmek için değil… zaten fark edilenler için." birebir çevrilmiş; "Oksitli / Antik Görünüm", "El İşçiliği", "Menşei Türkiye" yansıtılmış |
| K06 | Hikâye | GEÇTİ | Kaynak dışı astroloji/mitoloji iddiası yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 20 mm = Sheet E "20mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 13 g = Sheet G "13 gram"; site "~18 gr" kullanılmamış (LISTING_PROMPT §2); 09_details kartı 13 g |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4466–4469.HEIC + IMG_4470.MOV; registry drive.folder_id 1TFr92w1… |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15 = IMG_4466…4469 (korelasyon 1.0, düzenlenmemiş). Sekizgen mühür yüzü, çerçeveli dokulu oksitli zemin, kaya üzerinde kükreyen yeleli aslan, kalkık kuyruk, omuzlarda barok kıvrım + dört köşeli yıldız — web 02/04–08 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080 h264, kaynak IMG_4470.MOV (14.6 sn); 1/4/7/10. sn kareleri = aynı sekizgen aslan mühür yüzük |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ web 05/08 + gerçek 14/15 + video kare 7 yan yana: sekizgen çerçeve, kaya + aslan kompozisyonu, sağda kalkık kuyruk, çerçeve üst/alt süsleri, omuzda yıldız + kıvrımlar korunmuş. Not: kapakta aslan gövdesi/yelesi dökümden daha keskin ve kaslı (idealize); gerçek fotolarda yüzük parmakta döndürülmüş durduğundan aslan diyagonal görünüyor — kompozisyon aynı |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürünün yazısı yok; kapakta eklenmiş yazı, burç glifi (♌), damga veya taş yok; yıldız motifi dört köşeli (gerçek 15 yakın plan = web 07) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–15, toplam 4 gerçek); açıklamada mockup beyan satırı var; filigran yok; AI_MOCKUP yalnız 01 (D-040) |
| K16 | SEO başlığı | GEÇTİ | "Leo Zodiac Signet Ring, 925 Sterling Silver Roaring Lion Signet, Astrology Jewelry, Zodiac Birthday Gift" — "Signet" ve "Zodiac" 2'şer kez (sınırda, kural içinde) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime (sınırda) / 104 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "oxidized silver ring" / "sterling silver ring" 20 |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri tam (validator); Design details gerçek fotoğrafla uyumlu; RETURNS D-050 uyumlu; süreler "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / "micro gold plating over 925 sterling silver"; solid gold yalnız "on request"; gerçek altın beyanı yok |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No |
| K23 | Bölüm | GEÇTİ (not) | 61542697 = Symbolic Rings (sections.json); readback section true. Alternatif "Animal Rings" (61755321) de olabilirdi; burç teması için Symbolic makul |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 209.27×2×51.702 = 21.639,35508 → 21.639,36 TL = readback 21639.36 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 262.02×2×51.702 = 27.093,91608 → 27.093,92 TL = readback 27093.92; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.702 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Paket JSON/MD'de Sagittarius/Capricorn/archer/goat/centaur/Yay/Oğlak/Kıpçak/Ejderha yok; çeviri dosyası (operations/translations/work/4652316416.json) Schütze/Sagitario/Steinbock/Capricorne/Стрелец/Козерог/射手/山羊/Strzelec/Koziorożec/Skytten/Stenbock/Boogschutter/Steenbok içermiyor (yalnız Löwe/Leeuw/Lejon/Lew/лев/獅子). Kartlar 20 mm / 13 g. Not: 3 burç yüzüğünün Sheet değerleri (20 mm, 13 g, Y 209.27/262.02) gerçekten aynı — aynı fiyat kalıntı değil |
| K29 | Görsel sırası | GEÇTİ (not) | 01 AI kapak → 02 web → 03 gerçek düzenlenmemiş → 04–08 web → 09 detay → 11 ölçü → 13–15 gerçek → 20 bakım → ambalaj (D-041). UPLOAD_ORDER 14 + ambalaj = readback images 15; ambalajın Etsy'de son sırada olduğu readback'te tutulmuyor |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 15, videos 1, variants 90, prices, section, tags_13, title) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 98/100
Görsel/sadakat 29/30 (kapak aslanı dökümden daha keskin/kaslı, idealize −1) · SEO/içerik 25/25 · Teknik 14/15 (UPLOAD_ORDER manifest 09/11/20 kartlarını ve ambalajı listelemiyor; ambalajın son sırası readback'te doğrulanmıyor −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL — ≥90, kritik maddelerde KALDI yok.
**Düzeltme önerileri (yayını engellemez):**
1. ZIP-03 (isteğe bağlı): UPLOAD_ORDER manifestine kartlar + ambalaj eklenmeli; `DRAFT_READBACK.json`'a son görselin ambalaj olduğunu doğrulayan alan eklenmesi (öneri).
2. ZIP-07/ZIP-11 (bilgi): TASK-01 raporu burç rakip fiyatlarının ($14–$270) belirgin altında olduğumuzu not etmiş; fiyat D-003 gereği değiştirilmez.
