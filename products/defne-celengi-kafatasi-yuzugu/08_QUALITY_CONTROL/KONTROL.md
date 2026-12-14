# KONTROL.md — Defne Çelengi Kafatası Yüzüğü / Laurel Wreath Skull Ring (defne-celengi-kafatasi-yuzugu)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (ek p4) + ZIP-06 (API taslak) · Tarih: 2026-12-14
Etsy: Draft [4640088143](https://www.etsy.com/your/shops/me/listing-editor/edit/4640088143) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:15:46)
Puan: **92/100** (görsel 26/30 · SEO 23/25 · teknik 13/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **GEÇTİ → READY_FOR_APPROVAL (A-028)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | product.json sheet_rows 110–111, SKU Defne Çelengi Kafatası Yüzüğü-925/-gold; price_match satır eşleşmesi GEÇTİ |
| K02 ⚑ | Sarı değil (taslak anında) | GEÇTİ | Registry ETSY_DRAFT; boyama yalnız Active sonrası (D-020). Sheet'e doğrudan bakılmadı (D-028) |
| K03 ⚑ | Mükerrer yok | GEÇTİ | Registry history 17:55: API 64 aktif, taslak/inaktif 0, başlık/SKU eşleşmesi yok |
| K04 | Ürün adı | GEÇTİ | Laurel Wreath Skull Ring = site EN adı |
| K05 | Web açıklaması | GEÇTİ | 00_SOURCE/website_original_tr.md çevirisi |
| K06 | Hikâye | GEÇTİ | Defne çelengi (zafer/şan/ölümsüzlük), kafatası (mortalite/cesaret/isyan), karşıtlık — kaynakla aynı, ek iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 21 mm = Sheet "21mm"; site ölçüleri (yükseklik ~25 mm, kalınlık ~9,5 mm) kullanılmamış (doğru, LISTING_PROMPT §2) |
| K08 ⚑ | Birim | GEÇTİ | mm / g, çift birim yok (validator) |
| K09 ⚑ | Ağırlık | GEÇTİ | 12 g = Sheet. Not: site ~20 gr diyor (büyük fark) — ilan Sheet'i izliyor; firma teyidi önerilir |
| K10 | Drive klasörü | GEÇTİ | IMG_3661–3663 + IMG_3664.MOV (DRIVE_FILES.md) |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited + 14_real: defne çelenkli çatlak kafatası, omuzlarda yaprak dizisi, gövdede halat bilezik |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 (2,8 MB, IMG_3664 kaynaklı); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO (AI) ↔ 02 studio ↔ 03/14 real yan yana: çatlaklı kafatası, alında V çatlak, defne yaprak dizisi omuzlara iniyor, halat bilezik korunmuş. Farklar: gerçekte üst dişlerde belirgin **eksik diş boşluğu** var, AI'da diş sırası tam/düzenli; AI kafatası biraz daha geniş-yuvarlak, yapraklar daha keskin. Kritik değil (−4) |
| K14 ⚑ | Sembol | GEÇTİ | Kafatası + defne; ürüne olmayan yazı/damga yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13 + 14 düzenlenmemiş gerçek foto; açıklama sonunda mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 91 karakter |
| K17 | ≤15 kelime | GEÇTİ | 15 (sınırda) |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json (13/13 birebir) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` bölümler OK. "caesar skull ring" etiketi ve başlıktaki "Roman" kaynakta yok (defne=Yunan/Roma geçiyor, "Caesar" yok) — SEO yorumu, −1 |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated "over 925 sterling silver"; gerçek altın yalnız "SOLID GOLD ON REQUEST" |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Gold solidity=Gold plated (D-034); Adjustable/Spinner/Raw=No, Band color Silver; Solid/14k/Yellow gold yok |
| K23 | Bölüm | GEÇTİ | Gothic Rings (61723552) = listing.section = readback |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 21.095,24 TL = 205,98×2×51,207 (price_match = readback) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 25.822,67 TL = 252,14×2×51,207 (price_match = readback) |
| K26 ⚑ | Para birimi | GEÇTİ | TL, D-019 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (yüzük şablonu), readback checks.variants=true |
| K28 ⚑ | Kalıntı | GEÇTİ | Açıklama/başlık/etiket taraması: başka ürün adı yok; SKU/açıklama readback dışında (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 13 + ambalaj (D-041) = 14 = readback; 01 AI kapak (D-040), 03 düzenlenmemiş gerçek. Sıra readback'te yok, yalnız sayı doğrulandı |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok=true (18:15:46) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | A-028 — Samet elle yayınlar (D-021) |

**Notlar:** Sheet 12 g ↔ site ~20 gr çelişkisi (TASK-01 raporunda da listeli) firma sahibine sorulabilir; karar Sheet'ten yana, ilan doğru.
**Sonuç:** READY_FOR_DRAFT → yayın onayı bekliyor (READY_FOR_APPROVAL)
**Geri gönderilen departman ve düzeltmeler:** — (isteğe bağlı: ZIP-03 "caesar skull ring" etiketini kaynaklı bir terimle değiştirebilir)
