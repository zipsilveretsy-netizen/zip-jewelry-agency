# KONTROL.md — Akrep Yüzük / Scorpion Ring (akrep-yuzuk)
Kontrol eden: ZIP-05 (ZIP-TASK-02 zamanlı koşu, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (ek p3) + ZIP-06 (API taslak) · Tarih: 2026-12-13 17:31
Etsy: Draft [4639270801](https://www.etsy.com/your/shops/me/listing-editor/edit/4639270801) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 16:45:02)
Puan: **93/100** (görsel 27/30 · SEO 24/25 · teknik 12/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **GEÇTİ → READY_FOR_APPROVAL (A-020)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | product.json sheet_rows 98–99, SKU Akrep Yüzük-925/-gold; price_match satır eşleşmesi |
| K02 ⚑ | Sarı değil (taslak anında) | GEÇTİ | Registry ETSY_DRAFT; boyama yalnız Active sonrası (D-020) |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p3: API active 59 / draft 0, başlık+SKU eşleşmesi yok |
| K04 | Ürün adı | GEÇTİ | Scorpion Ring = Akrep Yüzük |
| K05 | Web açıklaması | GEÇTİ | 00_SOURCE/website_original_tr.md çevirisi |
| K06 | Hikâye | GEÇTİ | "Beklemeyi bilenlerin sembolü… sessiz kalır, unutturmaz" — kaynakla aynı, ek iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Yalnız ağırlık 12 g (Sheet); Sheet'te genişlik yok → ilanda genişlik yazılmamış (doğru) |
| K08 ⚑ | Birim | GEÇTİ | validator |
| K09 ⚑ | Ağırlık | GEÇTİ | 12 g = Sheet = site (~12 gr) |
| K10 | Drive klasörü | GEÇTİ | IMG_3621–3623 + IMG_3624.MOV (DRIVE_FILES.md) |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: açık ön, iki akrep başı karşı karşıya, segmentli gövde |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 (IMG_3624); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO (AI) ↔ 02 studio ↔ 03 real yan yana: açık ön uçta iki baş, segmentli gövde, dalgalı kenar bordürü, iç yüzde ajur desen korunmuş. Küçük fark: AI'da baş/pençe uçları biraz daha şematik ve band biraz daha yüksek görünüyor (puan −3, kritik değil) |
| K14 ⚑ | Sembol | GEÇTİ | Akrep figürü; ekstra yazı/damga yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13 + 14 gerçek foto; açıklamada mockup beyanı |
| K16 | SEO başlığı | GEÇTİ | 91 karakter |
| K17 | ≤15 kelime | GEÇTİ | 14 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json (13/13 birebir) |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring`, yüzük bölümleri tam |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated "over 925 sterling silver"; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi (Sterling silver, Gold) + Gold solidity=Gold plated; Adjustable/Spinner/Raw=No, Band color Silver; Solid/14k/taş kalıntısı yok |
| K23 | Bölüm | GEÇTİ | Animal Rings (61755321) — Gothic Rings da uygun; Samet tercihine açık |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 21.095,24 TL = 205,98×2×51,207 (readback) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 25.822,67 TL = 252,14×2×51,207 (readback) |
| K26 ⚑ | Para birimi | GEÇTİ | TL, D-019 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (yüzük şablonu) |
| K28 ⚑ | Kalıntı | GEÇTİ | Başlık/etiket/attribute temiz; SKU/açıklama readback dışında (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 13 + ambalaj (D-041) = 14 = readback; 01 AI kapak (D-040), 03 düzenlenmemiş gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok (16:45:02) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | A-020 — Samet elle yayınlar (D-021) |

**Notlar:** "wide band ring" etiketi ölçüyle desteklenmiyor (Sheet'te genişlik yok) ama görsellerle uyumlu. Site "Akrep Figürü" tekil diyor; gerçek fotoda açık önde iki akrep başı açıkça görülüyor → açıklamadaki "two scorpion figures" fotoğrafla doğrulandı.
