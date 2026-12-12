# KONTROL.md — Mühür Kolye / Seal Necklace (muhur-kolye)
Kontrol eden: ZIP-05 (ZIP-TASK-02 zamanlı koşu, bağımsız oturum) · Hazırlayan(lar): ZIP-TASK-01 + ZIP-00 (kopya doldurma) · Tarih: 2026-12-12
Etsy: 4638325368 (Vestal kopyası, state **inactive**) · Kaynak: yerel paket + `DRAFT_READBACK.json` (read_at 06:32:17). D-028: Etsy'ye girilmedi.
Puan: **66/100** (görsel 20/30 · SEO 23/25 · teknik 13/15 · fiyat/varyant 5/20 · taslak/politika 5/10) · Sonuç: **KRİTİK FAIL → REVISION_REQUIRED**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | product.json sheet_rows 78–79, SKU "Mühür Kolye-925/-gold" |
| K02 ⚑ | Sarı değil | GEÇTİ | AGENCY_STATUS: 7 boyanmamış listesinde |
| K03 ⚑ | Mükerrer yok | **KALDI** | Eski varyantsız Mühür taslağı 4638321370 hâlâ Etsy'de (API 403, Samet elle silecek — CHANGELOG 2026-12-12). Yayından önce silinmeli. |
| K04 | Ürün adı | GEÇTİ | "Seal Necklace" = Mühür; tüm kartlarda aynı |
| K05 | Web açıklaması | GEÇTİ | 00_SOURCE/website_original_tr.md çevirisi |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Height 27 mm = Sheet F; genişlik '11m' yazılmadı (Q-52, doğru davranış) |
| K08 ⚑ | Birim | GEÇTİ | Yalnız mm; Sheet cm sütununda "27mm" yazılı (veri notu) |
| K09 ⚑ | Ağırlık | GEÇTİ | 9 g = Sheet; site "~7 gr" çelişkisi → Sheet esas (not edildi) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md, IMG_3346/3347/3348 |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03 (ön, IMG_3346), 13 (arka, IMG_3347) |
| K12 ⚑ | Gerçek video | GEÇTİ | IMG_3348 → video_etsy.mp4; fill_copy eski videoyu silip yenisini yükler |
| K13 ⚑ | Görseller gerçeği temsil ediyor | **KALDI** | 01 HERO AI_MOCKUP sadık (4 zımba, çatlak, alt çukur korunmuş). **04_web.jpg (gemini AI arka yüz)**: gerçek arka yüz (13_real) köşeli/geometrik faset dokulu; AI görselde dalgalı-kazıma doku ve farklı çatlak izi → Design Lock ihlali. |
| K14 ⚑ | Gravür/sembol | GEÇTİ (koşullu) | "ZIP 925" damgası gerçekte var (13_real); 04'te de var ama doku farklı (K13) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | Açıklama sonunda mockup beyanı; düzenlenmemiş gerçek foto var (03) |
| K16 | SEO başlığı | GEÇTİ | |
| K17 | ≤15 kelime | GEÇTİ | 15 kelime, 98 karakter (listing_validator) |
| K18 ⚑ | 13 etiket | GEÇTİ | readback 13 = listing.json |
| K19 ⚑ | ≤20 karakter | GEÇTİ | listing_validator |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam (validator K20) |
| K21 ⚑ | Materyal | GEÇTİ | "Micro gold plating over 925 sterling silver"; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi Sterling silver+Gold, Gold solidity=Gold plated (D-034), Spinner=No. Not: listing.json'daki Primary color=Silver readback'te görünmüyor. |
| K23 | Bölüm | GEÇTİ | 61559495 = Symbolic Necklaces (templates/sections.json) |
| K24 ⚑ | 925 Gümüş fiyatı | **KALDI** | readback 21.050,33 TL ≠ beklenen **19.745,42 TL** (price_match: Y 192,8 × 2 × 51,207). Değer şablon/Vestal fiyatı. readback checks.prices=false. |
| K25 ⚑ | Mikro Altın fiyatı | **KALDI** | readback 25.767,70 TL ≠ beklenen **23.796,92 TL** (Y 232,36 × 2 × 51,207) |
| K26 ⚑ | Para birimi | GEÇTİ | TRY (D-019) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 20 varyant (5×2×2) korunmuş |
| K28 ⚑ | Önceki üründen kalıntı | ONAY BEKLİYOR | Metin/etiket/görsel/video değiştirildi; **fiyat** Vestal'dan kalma (K24–25). Inventory PUT 409 olduğu için varyant **SKU**'ları da kopyalanan ilandan kalmış olabilir — readback SKU okumuyor, doğrulanamadı. |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER: 01 hero → 03 gerçek → 04 → 09/11/12 → 13 → 20 (V4) |
| K30 ⚑ | Taslak kaydı / geri okuma | GEÇTİ (kısmi) | API readback var; all_ok=false (fiyat). State "inactive" (kopya önce aktif açılmış). |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | QC geçmedi; APPROVAL_QUEUE'ya yayın satırı eklenmedi |

**Geri gönderilen departman ve düzeltmeler:**
1. ZIP-06 / Samet elle: iki fiyat alanını 19.745,42 / 23.796,92 TL yap (20 varyantın tamamında) ve SKU'ları "Mühür Kolye-925" / "Mühür Kolye-gold" olarak kontrol et.
2. ZIP-03: 04_web.jpg'yi setten çıkar (arka yüzü zaten 13_real gerçek fotoğrafla gösteriyor) — ya da Samet sadakati açıkça kabul etsin.
3. Samet elle: eski taslak 4638321370'i sil (K03).
4. Sonra `etsy_draft.py --readback` yeniden çalıştır → QC tekrar.
