# KONTROL.md — Başmelekler Koruyucu Yüzük / Archangels Protector Ring (basmelekler-koruyucu-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-31-0600; registry history 06:25–06:58) · Tarih: 2026-12-31
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-31T06:26:54+03:00) + `backups/sheet-snapshots/urunler_2026-12-31.xlsx` (satır 258–259, openpyxl salt okuma, dolgu + data_only değerleri) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.702, ECB 2026-12-30). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py basmelekler-koruyucu-yuzuk` GEÇTİ (QC ayrıca Decimal ile elle hesapladı). Gerçek fotolar HEIC ile korelasyon (6/6 = 1.0), web görselleri 01_WEBSITE_IMAGES ile korelasyon (6/6 = 1.0), video ffmpeg ile 1/4/7/10. sn kareleri çıkarılıp görsel kontrol edildi.
Draft ID: **4652315952** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 258 (H 925 Ayar Gümüş, Y 196.08) / 259 (H Mikro Altın Kaplama, Y 235.65); A = .../basmelekler-koruyucu-yuzuk; SKU Başmelekler Koruyucu Yüzük-925 / -gold = product.json |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-31 snapshot A–Z dolgusu yok / FFEFEFEF (gri); FFFFFF00 yok. Registry sheet_yellow false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-121). Benzer: ZJ-003 "Başmelek Mikail Yüzüğü" (Sheet 9–10, aynı 10 mm / 10 g!) aktif ilan 4612280896 / 4630628997 "Saint Michael Ring" — görsel karşılaştırma (`products/basmelek-mikail-yuzugu/.../MIKAIL_SILVER_01_HERO_AI_v1.jpg`): halat kenarlı, kıvrım süslü tek Mikail figürlü farklı yüzük → mükerrer DEĞİL. `operations/analytics/listings_2026-12-31.json` (215) içinde "Archangels Protector" yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Archangels Protector Ring" = site EN adı; 09/20 kartları "ARCHANGELS PROTECTOR RING" |
| K05 | Web açıklaması | GEÇTİ | "koruma, bilgelik, şifa ve rehberlik… İnançla anlamını birleştiren zarif bir takı" birebir çevrilmiş |
| K06 | Hikâye | GEÇTİ (not) | Kaynak dışı tarih/teoloji iddiası yok. Not: site "Yuvarlak yüzeyde Michael silueti" diyor; ilan geniş bant olarak doğru tarif ediyor (gerçek fotoğrafa göre) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 10 mm = Sheet E "10mm"; D/F "-" kullanılmamış; site "Yükseklik ~11 mm / Kalınlık ~2.50 mm" kullanılmamış (LISTING_PROMPT §2) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim (validator çift birim yok) |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 10 g = Sheet G "10 gram"; site "~11 gr" kullanılmamış; 09_details kartı 10 g |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: klasör 1uvhnOvw…, IMG_4433–4438.HEIC + IMG_4439.MOV, sha256 kayıtlı; registry drive.folder_id aynı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16/17 = IMG_4433…4438 (korelasyon 1.0, düzenlenmemiş). Fotoğraflarda SAINT + RAPHAEL / MICHAEL / GABRIEL / URIEL isim şeritleri, kanatlı figür panelleri, kafes paneller — web 02/04–08 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080 h264, kaynak IMG_4439.MOV (12.9 sn); 1/4/7/10. sn kareleri = aynı bant yüzük (Mikail paneli + kafes + isim şeritleri) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ web 08 (mm1) / -7.webp + gerçek 13/16 yan yana: sıra RAPHAEL · kafes · SAINT · [Mikail, hale, kanat, çapraz kılıç] · MICHAEL · kafes · SAINT birebir; çift parlak kenar, bant oranı korunmuş. **Sapma:** kapak (ve sitenin CAD render'ları) kafes panelini düz X-ağ olarak gösteriyor; gerçek dökümde (13/16 yakın plan) kafes içinde **güneş/rozet diskleri** var. Figür sayısı/geometri değişmemiş |
| K14 ⚑ | Gravür/semboller | GEÇTİ (not) | Kapakta isim yazıları doğru yazımla (RAPHAEL, SAINT, MICHAEL); eklenmiş yazı/damga/taş yok. **Not:** açıklamadaki "engraved inscription on the inner band, as pictured" yalnız site görsellerine (05/06 = -4/-5.webp, mm2–4 CAD: "ST. MICHAEL… DEFEND ME… WISDOM AND PEACE…") dayanıyor; site metninde yok, gerçek fotolarda iç yüzey eldivenle kapalı → gerçek üründe DOĞRULANAMADI (firma görseli kaynağı olduğu için kritik saymadım) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–17, toplam 6 gerçek); açıklamada mockup beyan satırı var; filigran yok; AI_MOCKUP yalnız 01 (D-040) |
| K16 | SEO başlığı | GEÇTİ | "Archangels Protector Ring, 925 Sterling Silver Saint Michael Band, Christian Archangel Jewelry for Men" — ad başta; "Archangel(s)" 2 kez (sınırda) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 102 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "oxidized silver ring" / "sterling silver ring" 20 |
| K20 | Açıklama standardı | GEÇTİ (not) | Şablon bölümleri tam (validator); RETURNS D-050 uyumlu; süreler "estimates, not guarantees". Not: "lattice-pattern panels between the figures" eksik — Uriel ile Raphael arasında **düz parlak panel** var (web 05/06, gerçek 15) |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / "micro gold plating over 925 sterling silver"; solid gold yalnız "on request"; gerçek altın beyanı yok (validator riskli ifade yok) |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No |
| K23 | Bölüm | GEÇTİ | 61333630 = Religious Rings (`operations/etsy_api/templates/sections.json`); readback section check true |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.08×2×51.702 = 20.275,45632 → 20.275,46 TL = readback 20275.46 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 235.65×2×51.702 = 24.367,15260 → 24.367,15 TL = readback 24367.15; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.702 (ECB 2026-12-30, alındı 06:13) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Paket JSON/MD dosyalarında Leo/Lion/Zodiac/Heracles/Spartan vb. yok; kartlar "ARCHANGELS PROTECTOR RING", 10 mm / 10 g; çeviri dosyası (operations/translations/work/4652315952.json) yalnız Michael/Mikael varyasyonları |
| K29 | Görsel sırası | GEÇTİ (not) | 01 AI kapak (D-040) → 02 web → 03 gerçek düzenlenmemiş → 04–08 web → 09 detay → 11 ölçü → 13–17 gerçek → 20 bakım → ambalaj (D-041). UPLOAD_ORDER 16 + ambalaj = readback images 17. Ambalaj dosyası `brand/reference/PACKAGING_LAST_IMAGE.jpg` yerelde mevcut; Etsy'deki **son sıra** readback'te tutulmuyor (yalnız sayı). 08_web 2560×1288 (kare değil, küçük resimde kırpılır) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 17, videos 1, variants 90, prices, section, tags_13, title) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 93/100
Görsel/sadakat 28/30 (kapakta kafes panelleri gerçek dökümdeki güneş/rozet diskleri olmadan düz X-ağ −2) · SEO/içerik 21/25 (iç yüzey yazısı "as pictured" yalnız CAD/site render'ına dayanıyor, gerçekte doğrulanamadı −2; "lattice panels between the figures" düz paneli atlıyor −1; "guardian angel ring" etiketi başmelek kavramıyla örtüşmüyor, "catholic" etiketleri kaynakta yok −1) · Teknik 14/15 (UPLOAD_ORDER manifest 09/11/20 kartlarını ve ambalajı listelemiyor; ambalajın son sırada olduğu readback'te doğrulanmıyor −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL — ≥90, kritik maddelerde KALDI yok. (Registry etiketi: READY_FOR_APPROVAL; şablondaki READY_FOR_DRAFT aşaması taslak zaten kayıtlı olduğundan geçildi.)
**Düzeltme önerileri (yayını engellemez):**
1. ZIP-01 / Samet → firma sahibi (öneri): iç yüzeyde "ST. MICHAEL… DEFEND ME…" yazısı gerçek dökümde var mı? Yoksa ZIP-04 DETAILS'ten "engraved inscription on the inner band" ibaresini çıkarmalı (taslakta, yayından önce).
2. ZIP-04 (isteğe bağlı): "lattice-pattern panels between the figures" → "lattice panels with sunburst rosettes and a smooth polished panel"; "guardian angel ring" → "archangels ring" / "st michael band".
3. ZIP-03 (isteğe bağlı): kapak yeniden üretilirse kafes içindeki rozet diskleri korunmalı; UPLOAD_ORDER manifestine kartlar + ambalaj eklenmeli.
