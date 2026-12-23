# KONTROL.md — Antik Desen Bileklik / Ancient Pattern Bracelet (antik-desen-bileklik)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-23-0600) · Tarih: 2026-12-23
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T06:31:42+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 186–187, stdlib XML ile salt okuma) + `00_SOURCE/website_original_tr.md`. `price_match.py` / `listing_validator.py` koordinatör tarafından çalıştırıldı (GEÇTİ / 0 KALDI); fiyatlar bu QC'de Sheet Y ile elle yeniden hesaplandı.
Draft ID: **4646736118** · state draft
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 186 (H 925 Ayar Gümüş, Y 453.26) / 187 (H Mikro Altın Kaplama, Y 575.25); A = .../antik-desen-bileklik. B hücresinde sondaki "\n" |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot satır 186/187 A dolgusu yok; registry `sheet_yellow: false` |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek "antik desen" kaydı; `listings_2026-12-23.json`'da "Ancient Pattern"/"ID plate" başlıklı ilan yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Ancient Pattern Bracelet" (site EN adı yok; TR "Antik Desen Bileklik" sadık çeviri); kart 09 aynı |
| K05 | Web açıklaması | GEÇTİ | Antik desen motifleri, oksitli/antik yüzey, erkek bileklik ("for Men"), vintage stil (site JSON-LD "Vintage ve güçlü stil") |
| K06 | Hikâye | GEÇTİ | "Sürekliliğin sembolü… Zaman geçer, ama karakter kalır" sadık çeviri; kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 12 mm = Sheet E "12mm" (site ~12 mm ile de aynı); D/F "-" → ilanda yok |
| K08 ⚑ | Birimler | GEÇTİ | mm / g / cm tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | 40 g = Sheet G "40 gram" (site ~40 gr) |
| K10 | Drive klasörü | GEÇTİ | `DRIVE_FILES.md`: klasör 1ZWrmvWED9deBIfRB1HYPvknnQdTC5KDY, IMG_4055–4058 HEIC + IMG_4059.MOV; registry aynı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited: uzun orta plaka, elmas dokulu yan alanlar, altın tonlu kare çiçek detayı, S oymalı halkalar — 02_studio web görseliyle aynı |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 10.0 sn 608×1080 ← IMG_4059.MOV 10.17 sn 3840×2160 (kendi Drive videosu); readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (← `10_AI_MOCKUPS/ANTIK_01_HERO_AI_v1.png`, 06:30:08 → 01_hero.jpg 06:30:28) ↔ 02/03: plaka geometrisi (çapraz ok/elmas hatları, uç pimleri, kenar üçgen deseni), tek altın tonlu kare + 8 yapraklı çiçek, S-scroll curb halkalar, oymalı kutu kilit + yanındaki dikey çizgili parça birebir |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne yazı/damga/taş eklenmemiş; heykel/kabartma yalnız arka plan |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–15 gerçek); mockup beyanı açıklama sonunda |
| K16 | SEO başlığı | GEÇTİ | "Ancient Pattern Bracelet, 925 Sterling Silver Engraved ID Plate Curb Chain Bracelet for Men" — ürün adı başta; ID plate / curb chain görsel olarak doğru |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 91 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json, 13 tekil |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "curb chain bracelet"/"heavy chain bracelet" ≤20 |
| K20 | Açıklama standardı | GEÇTİ (not) | Tüm bölümler var; BRACELET LENGTH 17–23 cm (D-044) doğru, ancak "+1 cm" seçeneği metinde yok (21_bracelet_size kartında "+1 cm available for every length" var — D-015/D-016). RETURNS: iade kabul edilmez, D-050 uyumlu |
| K21 ⚑ | Materyal | GEÇTİ (not) | Micro Gold Plated doğru; gerçek altın yalnız "on request". Plakadaki "gold-tone square accent (as pictured)" materyal iddiası içermiyor; detayın materyali kaynakta yok (TASK-01 raporu da not etmiş) |
| K22 | Attributes | GEÇTİ | readback: Material Sterling silver + Gold, Gold solidity = Gold plated |
| K23 | Bölüm | GEÇTİ | readback shop_section_id 61973228 = "Gothic Bracelets" (sections.json; CHANGELOG 2026-12-12 açıldı) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 453.26×2×51.462 = 46.651,33 = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 575.25×2×51.462 = 59.207,03 = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 14 = 7 boy (17–23 cm) × 2 materyal (D-039/D-044) |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Metin/kartlarda başka ürün adı/SKU yok; kart 09 "ANCIENT PATTERN BRACELET", 12 mm / 40 g |
| K29 | Görsel sırası | GEÇTİ (not) | UPLOAD_ORDER: 01 AI kapak → 02 → 03 gerçek → … → 20_order_care → 21_bracelet_size; ambalaj fotosu `etsy_draft.py` tarafından 15. (son) olarak eklenir → readback images 15. D-041 karşılanıyor (21_bracelet_size 14., ambalaj son). Readback sırayı doğrulamıyor |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

Ek not: Registry `status` = "VISUAL_HERO_PENDING" ama `stage` ve son history kaydı "ETSY_DRAFT" (06:31) — status alanı güncellenmemiş.

## Puan: 96/100
Görsel/sadakat 29/30 (readback görsel sırasını doğrulamıyor −1) · SEO/içerik 23/25 (açıklamada "+1 cm" yok, kartla tutarsız −1; altın tonlu detayın materyali bilinmiyor −1) · Teknik 14/15 (registry status/stage tutarsızlığı −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik madde KALDI yok). Yayın Samet'te (D-021).
**Düzeltme önerileri (isteğe bağlı):** BRACELET LENGTH paragrafına "+1 cm extra length available for every length" eklenmesi (ZIP-04); altın tonlu kare detayın materyali firma sahibine sorulabilir; registry status alanı ETSY_DRAFT yapılmalı (ZIP-00).
