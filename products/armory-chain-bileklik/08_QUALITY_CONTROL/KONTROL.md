# KONTROL.md — Armory Chain Bileklik / Armory Chain Bracelet (armory-chain-bileklik)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-17-0600) · Tarih: 2026-12-17
Yöntem (D-028): Etsy/Chrome/API'ye girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-17T06:47:11+03:00) + `backups/sheet-snapshots/urunler_2026-12-17.xlsx` (satır 148–149) + `00_SOURCE/website_original_tr.md`. Araçlar: `listing_validator.py` (tümü GEÇTİ), `price_match.py armory-chain-bileklik` (GEÇTİ).
Draft ID: **4642297471** · Not: registry history 07:10:05 "API active doğrulandı" → QC'den önce yayınlanmış; canlı durum bu QC'de kontrol edilmedi.
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 148 (925, Y 469.75) / 149 (Mikro Altın, Y 608.22) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-16 boyasız; 12-17 sarı = yayın sonrası D-020 |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek Armory kaydı; canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Armory Chain Bracelet" = site EN adı, başlık başında |
| K05 | Web açıklaması | GEÇTİ | Site EN metniyle uyumlu |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Link width 9 mm = Sheet E "9mm"; boy 17–23 cm (D-039) |
| K08 ⚑ | Birimler | GEÇTİ | validator OK |
| K09 ⚑ | Ağırlık | ONAY BEKLİYOR | İlan + detay kartı 45 g = Sheet G "45 gram"; site TR/EN "18 g" → 2,5 kat fark. Kaynaklar çelişiyor; Sheet maliyet sütunları (I=115 $) tek başına hangisinin doğru olduğunu kanıtlamıyor. Firma sahibi/Samet teyidi zorunlu; yanlışsa canlı ilanda yanlış ağırlık var |
| K10 | Drive klasörü | GEÇTİ | IMG_3813–3815, 3817 + video IMG_3818 |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15 zikzak halkalı zincir, kanca kilit |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01 AI kapak v2 ↔ 15 gerçek foto: zikzak halkalar ve ince çubuk bağlantılar korunmuş; kilit açık iki kanca olarak gösterilmiş, halkalar gerçeğe göre biraz daha uzun/ince. Kabul sınırında. 02_studio (site render) ise üretimin kendi notuna göre gerçek üründen farklı bağlantı/kilit geometrisi taşıyor |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı yok |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto; mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ | Ad başta, 14 kelime |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 92 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | validator OK |
| K20 | Açıklama standardı | GEÇTİ (not) | Bölümler tam; boy 17–23 cm D-039 ile uyumlu. "+1 cm" (D-016) boy kartında (21_bracelet_size) var, açıklamada yok — tutarsız. RETURNS bileklik uyarlaması önceki bilekliklerle aynı (kara-lale, lonca, memento-mori) |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated doğru |
| K22 | Attributes | GEÇTİ | Sterling silver + Gold / Gold plated (D-034) |
| K23 | Bölüm | GEÇTİ | 61973228 Gothic Bracelets |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 469.75×2×51,283 = 48.180,38 = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 608.22×2×51,283 = 62.382,69 = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51,283 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 14 (7 boy × 2 finish, bileklik kilidi) |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "ARMORY CHAIN BRACELET"; ring metni yok |
| K29 | Görsel sırası | GEÇTİ | 01 AI kapak; 9 + ambalaj = readback 10 |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | D-021; registry 07:10 active |

## Puan: 89/100
Görsel/sadakat 25/30 (02_studio 735×403, kare değil, düşük çözünürlük ve gerçek üründen farklı geometri −3; kapakta kilit/halka oranı sapması −2) · SEO/içerik 23/25 ("+1 cm" kart↔açıklama tutarsızlığı −1; "BRACELET LENGTH" başlığı şablondaki "BRACELET SIZE"tan farklı −1) · Teknik 11/15 (ağırlık 45 g ↔ 18 g teyitsiz −4) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** REVISION (puan <90). Kritik KALDI yok; K09 ONAY BEKLİYOR. İlan zaten aktif → yanlış ağırlık riski canlıda.
**Geri gönderilen departman ve düzeltmeler:**
1. ZIP-01/Samet: firma sahibinden ağırlık teyidi (45 g mı 18 g mı). 18 g ise açıklama + 09_details kartı düzeltilir (canlı düzenleme Samet onayıyla).
2. ZIP-03: 02_studio (735×403 render) ilandan çıkarılması veya ≥2000 px gerçek/sadık görselle değiştirilmesi.
3. ZIP-04: açıklamaya "+1 cm extra length available on request" satırı (D-016) veya kartla uyum.
