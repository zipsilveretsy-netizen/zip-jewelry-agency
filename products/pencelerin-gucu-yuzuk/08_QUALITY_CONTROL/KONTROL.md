# KONTROL.md — Pençelerin Gücü Yüzük / Claw Ring (pencelerin-gucu-yuzuk)
Kontrol eden: ZIP-05 (ZIP-TASK-02 zamanlı koşu, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (ek p3) + ZIP-06 (API taslak) · Tarih: 2026-12-13 17:31
Etsy: Draft [4639272073](https://www.etsy.com/your/shops/me/listing-editor/edit/4639272073) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 16:47:24)
Puan: **86/100** (görsel 20/30 · SEO 23/25 · teknik 13/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **KRİTİK FAIL (sadakat, K13) → REVISION (T-0008, A-022)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | sheet_rows 96–97, SKU Pençelerin Gücü Yüzük-925/-gold |
| K02 ⚑ | Sarı değil | GEÇTİ | Registry ETSY_DRAFT |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p3 API kontrolü: eşleşme yok |
| K04 | Ürün adı | GEÇTİ | Site EN adı "Power of the Claws Ring"; başlık "Claw Ring", açıklamada tam ad |
| K05 | Web açıklaması | GEÇTİ | TR metin çevirisi |
| K06 | Hikâye | GEÇTİ | "doğanın en ilkel savunma biçimi… heykelsi karakter" — kaynakla aynı |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 17 mm = Sheet (D-044: Sheet esas). Not: sitede aynı 17 mm "yükseklik" olarak geçiyor |
| K08 ⚑ | Birim | GEÇTİ | validator |
| K09 ⚑ | Ağırlık | GEÇTİ | 12 g = Sheet (site EN 14 g → Sheet esas, D-044) |
| K10 | Drive klasörü | GEÇTİ | IMG_3617–3619 + IMG_3620.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: 3 parmak, kıvrık tırnaklar, açık form |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4; readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | **KALDI** | 01 HERO (AI) ↔ 03 real ↔ 02 studio yan yana: gerçekte tırnaklar **kısa ve aşağı kıvrık kanca** formunda; AI kapakta tırnaklar **uzun, neredeyse düz sivri mızrak** gibi (parmak boyuna yakın) ve dışa doğru uzanıyor. Tırnak, tasarımın ana motifi → Design Lock geometri sapması. Parmak sayısı (3) ve açık form doğru; parmaklardaki girdap/göz kabartması AI'da kaybolmuş, yerine genel kaba doku |
| K14 ⚑ | Sembol | GEÇTİ (kısmen) | Pençe motifi var ama ana form (tırnak) değişmiş — K13 |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03/13/14 gerçek foto + mockup beyanı |
| K16 | SEO başlığı | GEÇTİ | 82 karakter |
| K17 | ≤15 kelime | GEÇTİ | 14 |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated doğru |
| K22 | Attributes | GEÇTİ | Material multi + Gold solidity=Gold plated; kalıntı yok |
| K23 | Bölüm | GEÇTİ | Gothic Rings (61723552) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 21.095,24 TL = 205,98×2×51,207 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 25.822,67 TL = 252,14×2×51,207 |
| K26 ⚑ | Para birimi | GEÇTİ | TL |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 |
| K28 ⚑ | Kalıntı | GEÇTİ | SKU/açıklama readback dışı (IB-008) |
| K29 | Görsel sırası | GEÇTİ | 13 + ambalaj = 14 = readback |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | all_ok (16:47:24) |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | K13 düzelmeden yayına hazır değil |

**SEO notu (−2):** Açıklamada "each ending in a long, smooth, pointed talon" — "long" ifadesi büyük olasılıkla AI kapaktan türedi (IB-011 ile aynı örüntü); gerçek tırnaklar kısa-orta boy ve kıvrık. Öneri: "each ending in a curved, pointed talon".

**Düzeltme (ZIP-03 → ZIP-06, taslak üzerinde):**
1. Yeni 01 HERO (ChatGPT, ≤3 deneme): referans 03_real + 02_studio; promptta "short, downward-hooked curved talons; swirl and eye relief on the fingers; three fingers, open wrap form" zorunlu. Zoom karşılaştırması ile KABUL.
2. Eski AI kapak taslaktan kaldırılır, yenisi rank 1 (D-043 güvenli yöntem; overwrite yok).
3. ZIP-04: açıklamada "long, smooth" → "curved".
4. Yeniden readback → ZIP-TASK-02 tekrar QC.
