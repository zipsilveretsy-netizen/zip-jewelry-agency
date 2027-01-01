# KONTROL.md — Kıpçak Yüzük / Kipchak Warrior Ring (kipcak-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2027-01-01-0600; registry history 06:24–06:41) · Tarih: 2027-01-01 (QC ~06:55–07:05)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2027-01-01T06:24:18+03:00) + `backups/sheet-snapshots/urunler_2027-01-01.xlsx` (satır 254–255, openpyxl salt okuma, data_only + dolgu) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.838, ECB 2026-12-31, alındı 06:13:33). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py kipcak-yuzuk` GEÇTİ (QC ayrıca elle hesapladı). Gerçek fotolar HEIC ile korelasyon (5/5 ≥ 0.99998), web görselleri 01_WEBSITE_IMAGES ile korelasyon (6/6 ≥ 0.99999), video ffmpeg ile 0/3/6/9. sn kareleri çıkarılıp görsel kontrol edildi; kapak web ön görünüşüyle (08_web = -5.webp) yan yana incelendi.
Draft ID: **4652973333** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 254 (H 925 Ayar Gümüş, Y 215.86) / 255 (H Mikro Altın Kaplama, Y 271.91); A = .../kipcak-925-ayar-gumus-yuzuk = product.json website_url; SKU Kıpçak Yüzük-925 / -gold = product.json |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 01-01 snapshot A–Z dolgusu 00000000 / FFEFEFEF; FFFFFF00 yok. Registry durum ETSY_DRAFT |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-125). Aynı adlı ZJ-074 **Kıpçak Kolye** (Sheet 152–153, 17 mm / 8 g, aktif 4642306159 "Kipchak Warrior Necklace") = farklı ürün (kolye/pandantif). `operations/analytics/listings_2027-01-01.json` içinde "Kipchak Warrior Ring" yok; Spartan/Gothic Knight/Valkyrie yüzükleri farklı tasarımlar. Sheet'te başka Kıpçak Yüzük satırı yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Kipchak Warrior Ring" ← site "Kıpçak Yüzük" (EN site adı yok); kartlar 09/20 "KIPCHAK WARRIOR RING" |
| K05 | Web açıklaması | GEÇTİ | "Verdiğin söz, en çok zor günlerde…", "sorumluluk almanın gücü", "kendine verdiğin bir söz" birebir çevrilmiş |
| K06 | Hikâye | GEÇTİ | Kaynak dışı tarih iddiası yok ("named after a historic Turkic people… inspired by the steppe history" = site) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 25 mm = Sheet E "25mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim (validator çift birim yok) |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 14 g = Sheet G "14 gram"; site "11 gram" kullanılmamış (LISTING_PROMPT §2); 09_details kartı 25 mm / 14 g |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: klasör 1cKuzjwq…, IMG_4445–4449.HEIC + IMG_4450.MOV, sha256 kayıtlı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16 = IMG_4445…4449 (korelasyon ≈1.0, düzenlenmemiş); miğferli bıyıklı yüz, zincir zırh, rozetler, düğüm omuzlar = web 02/04–08 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080 h264, kaynak IMG_4450.MOV (13.3 sn); kareler aynı yüzük (ön, yan profil, omuz düğüm deseni) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero ↔ 08_web: sivri konik miğfer + orta sırt, 2 perçin, iki yanda rozet madalyon, iki yanda zincir zırh, kıvrık bıyık, omuzlarda kıvrım + düğüm kabartması, bant konikliği birebir. Figür/geometri değişmemiş. Küçük not: kapakta kabartma gerçek dökümden biraz daha parlak/az oksitli |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Kapakta eklenmiş yazı, damga, logo, taş yok; arka plan bozkır/yurt/atlar/kırmızı sancak (yazısız). Açıklamadaki "two small round studs on the brow band" sınırda (üst perçin alın bandının hemen üstünde) — görselle uyumlu sayıldı |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–16, toplam 5 gerçek); açıklamada mockup beyan satırı var; filigran yok; AI_MOCKUP yalnız 01 (D-040) |
| K16 | SEO başlığı | GEÇTİ (not) | "Kipchak Warrior Ring, 925 Sterling Silver Turkic Helmet Warrior Ring, Historical Mens Statement Ring" — ad başta; "Mens" kaynakta yok (IB-021 tekrarı) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 100 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "sterling silver ring" / "oxidized silver ring" 20 |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri tam (validator); RETURNS D-050 uyumlu; süreler "estimates, not guarantees"; ring size TR→US tablosu |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / "micro gold plating over 925 sterling silver"; solid gold yalnız "on request"; riskli ifade yok |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No. listing.json "Recipient: boş" iç not, Etsy'ye gitmemiş |
| K23 | Bölüm | GEÇTİ | 61339250 = Historical Rings (`operations/etsy_api/templates/sections.json`); readback section check true |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 215.86×2×51.838 = 22.379,50136 → 22.379,50 TL = readback 22379.5 = price_match |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 271.91×2×51.838 = 28.190,54116 → 28.190,54 TL = readback 28190.54 = price_match; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.838 (ECB 2026-12-31, alındı 06:13, <36 sa) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 (2 materyal × 45 ölçü, önceki yüzüklerle aynı); yeni materyal/Solid Gold eklenmemiş |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Paket JSON/MD dosyalarında necklace/pendant/kolye/dragon/archangel/zodiac yok; Kıpçak Kolye ölçüleri (17 mm / 8 g) hiçbir yerde yok; kartlar "KIPCHAK WARRIOR RING" 25 mm / 14 g; çeviri `operations/translations/work/4652973333.json` 10 dil (de fr nl it es pt pl sv ru ja), yalnız 25 mm / 14 g, kolye kelimeleri yok |
| K29 | Görsel sırası | GEÇTİ (not) | 01 AI kapak (D-040) → 02 web → 03 gerçek düzenlenmemiş → 04–08 web → 09 detay → 11 ölçü → 13–16 gerçek → 20 bakım → ambalaj (D-041). UPLOAD_ORDER 15 + ambalaj = readback images 16. `brand/reference/PACKAGING_LAST_IMAGE.jpg` mevcut; Etsy'deki son sıra readback'te tutulmuyor (yalnız sayı) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 16, videos 1, variants 90, prices, section, tags_13, title) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 29/30 (kapakta kabartma gerçek dökümden biraz daha parlak/az oksitli −1) · SEO/içerik 23/25 ("Mens" başlıkta + "mens statement ring"/"gift for him" kaynakta kitle yok −1; "knight helmet ring" Avrupa şövalyesi çağrışımı, "medieval ring" kaynakta yok −1) · Teknik 14/15 (UPLOAD_ORDER manifesti 09/11/20 kartlarını ve ambalajı listelemiyor; ambalajın son sırası readback'te doğrulanmıyor −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL — ≥90, kritik maddelerde KALDI yok.
**Notlar / düzeltme önerileri (yayını engellemez):**
1. Veri farkı: site ağırlığı 11 g, Sheet 14 g. İlan kurala uygun olarak Sheet'i kullanıyor; firma sahibine hangisinin doğru olduğu sorulabilir (isteğe bağlı).
2. ZIP-04 (isteğe bağlı): "knight helmet ring" → "turkic warrior ring" / "nomad warrior ring"; başlıktaki "Mens" kaldırılabilir (IB-021).
3. Registry history sırası tutarsız: SOURCE_COLLECTION 06:30, READY_FOR_DRAFT 06:24'ten sonra yazılmış (kayıt saati hatası, içerik etkisi yok).
