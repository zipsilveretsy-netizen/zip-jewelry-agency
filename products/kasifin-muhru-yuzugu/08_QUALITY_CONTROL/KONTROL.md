# KONTROL.md — Kaşifin Mührü Yüzüğü / Explorer's Seal Ring (kasifin-muhru-yuzugu)
Kontrol eden: ZIP-05 (ZIP-TASK-02 zamanlı koşu, bağımsız oturum) · Hazırlayan: ZIP-TASK-01 ek p1 (ZIP-00/ZIP-03/ZIP-04/ZIP-06) · Tarih: 2026-12-12 18:0x
Etsy: 4638569443 (state **draft**) · Kaynak: yerel paket + `DRAFT_READBACK.json` (read_at 16:46:33). D-028: Etsy'ye girilmedi.
Puan: **92/100** (görsel 26/30 · SEO 24/25 · teknik 14/15 · fiyat/varyant 20/20 · taslak/politika 8/10) · Sonuç: **READY_FOR_APPROVAL** (kritik hata yok)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | product.json sheet_rows 86–87, SKU Kaşifin Mührü Yüzüğü-925 / -gold |
| K02 ⚑ | Sarı değil | GEÇTİ | registry sheet_yellow=false |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 API mükerrer kontrolü (52 aktif, başka draft yok); tek taslak id |
| K04 | Ürün adı | GEÇTİ | listing/card/kartlar tutarlı |
| K05 | Web açıklaması | GEÇTİ | 00_SOURCE/website_original_tr.md çevirisi/özeti |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 16 mm = Sheet (card.json source=Sheet) |
| K08 ⚑ | Birim | GEÇTİ | mm / g, çift birim yok (validator) |
| K09 ⚑ | Ağırlık | GEÇTİ | 17 g = Sheet; site ~15 g çelişkisi → Sheet esas (LISTING_PROMPT §2) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md, 3 HEIC + MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited + 13/14 (Drive HEIC) |
| K12 ⚑ | Gerçek video | GEÇTİ | 03_REAL_VIDEO MOV → video_etsy.mp4; readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO AI_MOCKUP: 8 kollu pusula yıldızı, kare çerçeveli N/E/S/W, çentikli kadran + halat bordür, barok omuz kıvrımları gerçek 13/14 ve web render 05–07 ile uyumlu. Sette 3 YZ görsel (01, 02 'ultra-realistic-studio', 04 'gemini' el çekimi); 02/04 IB-009 gereği gerçek fotoğrafla karşılaştırıldı — pusula ve omuz geometrisi tutarlı, belirgin sapma görülmedi. Gerçek foto 3 adet (03/13/14). |
| K14 ⚑ | Gravür/sembol | GEÇTİ | Ürüne olmayan damga/yazı eklenmemiş (yan yana inceleme) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | Açıklama sonunda mockup beyanı; düzenlenmemiş gerçek foto 3. sırada |
| K16 | SEO başlığı | GEÇTİ | readback başlık = listing.json |
| K17 | ≤15 kelime / ≤140 karakter | GEÇTİ | listing_validator |
| K18 ⚑ | 13 etiket | GEÇTİ | readback 13 = listing.json |
| K19 ⚑ | ≤20 karakter | GEÇTİ | listing_validator |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam + RING SIZE GUIDE (validator --ring) |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated doğru; gerçek altın yalnız "on request"; riskli iddia yok |
| K22 | Attributes | GEÇTİ | Adjustable No, Band color Silver, Material multi Sterling silver+Gold, Gold solidity=Gold plated (D-034), Raw No, Spinner No — şablon kalıntısı (taş vb.) yok |
| K23 | Bölüm | GEÇTİ | 61542697 = Symbolic Rings (templates/sections.json) |
| K24 ⚑ | 925 Gümüş fiyatı | GEÇTİ | readback 25.485,72 TL = price_match (Y 248.85 × 2 × 51,207) |
| K25 ⚑ | Mikro Altın fiyatı | GEÇTİ | readback 31.562,97 TL = price_match (Y 308.19 × 2 × 51,207) |
| K26 ⚑ | Para birimi | GEÇTİ | TRY (D-019) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (45 ölçü × 2 materyal), yüzük şablonu |
| K28 ⚑ | Önceki üründen kalıntı | GEÇTİ (kısmi) | Başlık/etiket/fiyat/attribute temiz; SKU readback'te okunmuyor (IB-008) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER V4: 01 hero → 02 → 03 gerçek → web → 09/11 kart → 13/14 gerçek → 20 (12 görsel = readback) |
| K30 ⚑ | Taslak kaydı / geri okuma | GEÇTİ | API readback all_ok=true; açıklama metni readback'te karşılaştırılmıyor |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | APPROVAL_QUEUE: YAYINA HAZIR — Samet elle yayınlar (D-021) |

**Notlar (kritik değil):**
- Readback başlığı 'Explorer&#39;s' (API HTML-escape). etsy_draft.py unescape ile all_ok verdi; Etsy editöründe başlığın düz kesme işaretiyle ('Explorer's') göründüğünü Samet yayın öncesi bir bakışta teyit etsin.
- 12 görselin 3'ü YZ (01/02/04): açıklamadaki mockup beyanı mevcut; politika açısından uygun, oran diğer ürünlerden yüksek.
