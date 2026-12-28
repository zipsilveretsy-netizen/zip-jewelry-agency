# KONTROL.md — Hermes Kanatlı Yüzük / Hermes Winged Ring (hermes-kanatli-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-28-0600) · Tarih: 2026-12-28 (QC ~07:15–07:40 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-28T06:33:41+03:00) + `backups/sheet-snapshots/urunler_2026-12-28.xlsx` (satır 244–245, openpyxl salt okuma) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py hermes-kanatli-yuzuk` GEÇTİ (QC ayrıca elle hesapladı).
Draft ID: **4649958032** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 244 (H 925 Ayar Gümüş, Y 304.89) / 245 (H Mikro Altın Kaplama, Y 387.31); A = .../hermes-kanatli-yuzuk. Not: satır 234–235 "Hermes Kanatlı Kolye" ayrı ürün (kolye), karışmamış |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-28 snapshot A–Z dolgusu 00000000/FFEFEFEF/FFFFFFFF; sarı (FFFFFF00) yok |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-119); `operations/analytics/listings_2026-12-28.json` (203 ilan) içinde "Hermes" yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Hermes Winged Ring" (başlık, açıklama, 09/20 kartları) = Hermes Kanatlı Yüzük |
| K05 | Web açıklaması | GEÇTİ | "gümüş tonlarındaki figürün baş kısmında altın kanatlar ve sembolik güneş motifi… hız, zeka ve koruyuculuk" sadık çevrilmiş |
| K06 | Hikâye | GEÇTİ | Kaynakta olmayan iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 32 mm = Sheet E "32mm"; D/F "-" kullanılmamış; site "~9mm/~3mm" kullanılmamış (D-044) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, tek birim (validator çift birim yok) |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 21 g = Sheet G "21 gram" (site "~20 gr" — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4335–4338.HEIC + IMG_4339.MOV |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15: miğferli genç yüz, 2 altın kanat, miğfer önünde yüzlü güneş, omuzlarda kanatlı caduceus — web 02/04/05/06 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 = IMG_4339.MOV (12,7 sn) kırpması, 12,0 sn 608×1080; 5. sn karesi aynı yüzük (gerçek çekim) |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ 03/13/14/15 + web 06: 2 altın kanat (sol tam tüylü, sağ iç yüz görünüyor — gerçekle aynı), yüzlü güneş miğfer önünde, kıvırcık saç, miğfer bandı, omuzda caduceus. **Zeus sızıntısı YOK**: sakal, şimşek, taç/defne, asa yok. Sapmalar: (a) caduceus kapakta yatay + altında bıçak benzeri uzantı; gerçekte dikey, kanatları üstte (bu sapma web render 02/04/05/06'da da var, kapak web 06'dan türemiş); (b) yüz hatları gerçekten biraz daha sert/erkeksi. Kritik değil |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Eklenen yazı/damga/taş yok; taş yok (gerçekte de yok); güneş + caduceus korunmuş |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto (+13/14/15); açıklamada mockup beyan satırı var; AI_MOCKUP 1 (D-022 ≤3). Not: web görselleri dosya adına göre Freepik üretimi (02/04/05/06) → ilanda 5 YZ kökenli görsel |
| K16 | SEO başlığı | GEÇTİ | "Hermes Winged Ring, 925 Sterling Silver Greek God Head Ring, Gold Wings Mythology Ring" — "Gold Wings" görsel ifadesi, materyal iddiası değil |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 86 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "mens statement ring" (19) |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri + RING SIZE GUIDE tam; RETURNS D-050 uyumlu; süreler "estimated / not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gümüş varyantı "micro gold plated wings, as pictured" (dürüst, gerçek fotolarla uyumlu); solid gold yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, **Gold solidity = Gold plated**, Band color Silver, Adjustable/Raw/Spinner No |
| K23 | Bölüm | GEÇTİ | 61388194 = Mythology Rings (`operations/etsy_api/templates/sections.json`) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 304.89×2×51.604 = 31.467,0871 → **31.467,09 TL** = readback 31467.09 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 387.31×2×51.604 = 39.973,4905 → **39.973,49 TL** = readback 39973.49; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90; her finish için tek fiyat değeri (tüm ölçülerde aynı) |
| K28 ⚑ | Kalıntı yok | GEÇTİ | listing.json/listing.md/product/card içinde "Zeus/Herakles/Spartan" yok (grep); kartlar "HERMES WINGED RING"; 11_ring_size genel şablon |
| K29 | Görsel sırası | GEÇTİ (not) | UPLOAD_ORDER 12 dosya (01 AI kapak D-040, 03 düzenlenmemiş gerçek, 09/11 kartlar dahil, 20 order_care) + ambalaj (etsy_draft.py D-041) = readback images 13. Sıra readback'te yok → Etsy'deki gerçek sıra DOĞRULANAMADI (adet tutarlı) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, 8/8 checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 94/100
Görsel/sadakat 27/30 (caduceus yönü/bıçak uzantısı −1; yüz hatları −1; 5 YZ kökenli görsel −1) · SEO/içerik 23/25 ("mercury ring" etiketi kaynakta yok, Roma karşılığı çağrışımı −1; "caduceus engraved" — gerçekte kabartma −1) · Teknik 14/15 (UPLOAD_ORDER notu "AI_MOCKUP yok" eski/çelişkili, manifestte 09/11/20 yok; görsel sırası readback'te yok −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** "engraved" → "in relief" (ZIP-04). İleride kapak yenilenirse caduceus'un dikey, kanatları üstte olduğunu prompta ekle (ZIP-03). UPLOAD_ORDER.json `note` alanını güncelle (ZIP-03). DRAFT_READBACK'e görsel sırası (dosya adı/rank) eklensin (ZIP-06).
