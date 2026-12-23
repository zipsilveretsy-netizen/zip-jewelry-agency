# KONTROL.md — Kuru Kafa Tektaş Yüzük / Skull Solitaire Ring (kuru-kafa-tektas-yuzuk-925-ayar-oksitli-gumus)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan: ZIP-00 (ZIP-TASK-01 ek üretim, parti extra-2026-12-23-p6) · Tarih: 2026-12-23 (QC ~19:20–19:40 +03)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T17:32:56+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 206–207, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar (QC kendisi koştu): `price_match.py` GEÇTİ; `listing_validator.py --ring` 8/8 GEÇTİ.
Draft ID: **4647053508** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 206 (H 925 Ayar Gümüş, Y 192.79) / 207 (H Mikro Altın Kaplama, Y 229.06); A = .../kuru-kafa-tektas-yuzuk-925-ayar-oksitli-gumus |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | Snapshot A206/A207 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek ZJ-101; `listings_2026-12-23.json`'da "Solitaire" başlıklı ilan yok (diğer kafatası ilanları farklı ürünler). Canlı tarama yapılmadı (D-028) |
| K04 | Ürün adı | GEÇTİ | "Skull Solitaire Ring" (TR "Kuru Kafa Tektaş"; sitede EN ad yok — sadık çeviri) |
| K05 | Web açıklaması | GEÇTİ | "Not an ordinary engagement ring… not death, but a bond that outlasts time… gothic and biker spirit… point of light" sadık çeviri |
| K06 | Hikâye | GEÇTİ | Sitedeki "ömür boyu bakım garantisi", "5 iş günü", "ücretsiz kargo", "Doğal Taş Seçeneği" ilana **taşınmamış** (doğru) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 11 mm = Sheet E206/E207 "11mm"; sitedeki "7×7 mm" taş ölçüsü Sheet'te olmadığı için yazılmamış (doğru) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ (not) | İlan + 09_details "9 g" = Sheet G "9 gram". Site "~6.5 gram" diyor — Sheet esas; firma sahibine bilgi |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4112–4115.HEIC + IMG_4116.MOV, klasör 1K2df2Fl… |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited / 13 / 14 / 15: kırmızı prenses kesim taş, 4 uzun tırnak, iki yanda kafatası, nervürlü V çerçeve, oluklu bant |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn 608×1080 (kaynak IMG_4116.MOV 3840×2160, 12.65 sn); 4. sn karesi aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (SKULLSOL_01_HERO_AI_v1) ↔ refs/ref1–3: kare prenses taş + 4 tırnak, V nervürlü taş yuvası, kafatası üstündeki ok-balıksırtı deseni, kafatası altındaki dalgalı oluklar, düz iç bant korunmuş. Kapakta taş koyu nar/garnet kırmızısı, gerçek fotolarda (13/14/15) daha parlak yakut-pembe kırmızı (−1) |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenmiş damga/yazı/taş yok; mum, gül, eski kitap sahne dekoru |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada; mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ | "Skull Solitaire Ring, 925 Sterling Silver Red Princess Cut Stone Gothic Engagement Ring" — taş adı (CZ/zircon) başlıkta yok, "Red … Stone" genel ifade (D-025 uyumlu); "engagement" kaynakta var ("nişan yüzüğü") |
| K17 | Başlık ≤15 kelime | GEÇTİ | 13 kelime / 87 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "alternative wedding" 19 |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam; taş yalnız "red princess-cut stone (cubic zirconia)" — "zircon"/doğal taş/yakut iddiası yok; RETURNS D-050 uyumlu; teslim tahmini |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Sterling silver + Gold, Gold solidity = Gold plated (D-034); Gemstone "Cubic zirconia" (listing.json) |
| K23 | Bölüm | GEÇTİ | shop_section_id 61723552 = "Gothic Rings" = listing.json |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 192.79×2×51.462 = 19.842,72 TL = readback = price_match |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51.462 = 23.575,77 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (FX_RATE.json, ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09/20 kartları "SKULL SOLITAIRE RING"; başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak, 3. gerçek foto; 12 dosya + ambalaj = readback images 13 (D-041) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 29/30 (kapak taş tonu gerçek fotodan koyu −1) · SEO/içerik 24/25 ("skull gift" zayıf/genel etiket −1) · Teknik 14/15 (registry status NEW_PRODUCT / stage ETSY_DRAFT / history tek satır — tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç: READY_FOR_APPROVAL** (kritik hata yok). Samet elle yayınlar (D-021).
**Öneriler (isteğe bağlı):** "skull gift" → "skull wedding ring" gibi daha spesifik (ZIP-04); Sheet 9 g ↔ site ~6.5 g farkı firma sahibine bilgi; registry status eşitleme (ZIP-00).
