# KONTROL.md — Kara Krater Yüzük / Black Crater Ring (kara-krater-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-26-p7) · Tarih: 2026-12-26 (QC ~21:20–21:45 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:29:09+03:00) + `backups/sheet-snapshots/urunler_2026-12-26.xlsx` (satır 218–219, openpyxl salt okuma) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py kara-krater-yuzuk` GEÇTİ (QC ayrıca elle hesapladı).
Draft ID: **4648997710** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 218 (H 925 Ayar Gümüş, Y 202.68) / 219 (H Mikro Altın Kaplama, Y 248.84); A = .../kara-krater-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-26 snapshot A–C dolgusu sarı değil (00000000/FFFFFFFF) |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-106); `operations/analytics/listings_2026-12-26.json` (181 ilan) içinde "Crater" yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Black Crater Ring" (başlık, açıklama, 09/20 kartları) = Kara Krater |
| K05 | Web açıklaması | GEÇTİ | "Bir darbenin izi değil. Bir şeyin yerinden sökülmüş hâli. Geriye sadece sessiz bir boşluk kaldı" sadık çevrilmiş |
| K06 | Hikâye | GEÇTİ (not) | "looks as if shaped by impact and time… quiet tension" yorum cümlesi (kaynakta yok, "looks as if" kalıbıyla; kabul edilebilir) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 17 mm = Sheet E "17mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, tek birim |
| K09 ⚑ | Ağırlık | GEÇTİ | 11 g = Sheet G "11 gram" (site "~10 gr" — D-044 gereği Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4278–4282.HEIC (video yok) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16: oval mühür, düz mat alan + kraterli doku, 2 siyah taş; web 04/05 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ (not) | Drive'da video yok → video_etsy.mp4 PHOTO_MOTION 12.0 sn 1080×1080 (D-012 izinli); 4. sn karesi = gerçek foto, aynı yüzük. Gerçek çekim değil |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero ↔ 03/13/16 + web 04: oval yüz, düz mat alan krater bölgesiyle çapraz sınır, kraterler omuzlara iniyor, 2 siyah taş krater bölgesinde düz alan sınırında. Kapakta düz alan oranı biraz büyük; kabul edilebilir |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Eklenen yazı/damga/taş yok; taş sayısı 2 = gerçek |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–16); açıklamada mockup beyan satırı; filigran yok (02/04/05 sağ alt köşe kontrol). Not: site görselleri dosya adına göre Gemini üretimi (02/04/05) → kapakla birlikte ilanda 4 YZ kökenli görsel (D-022 "≤3 AI" yalnız AI_MOCKUP için sayılıyor) |
| K16 | SEO başlığı | GEÇTİ | "Black Crater Ring, 925 Sterling Silver Hammered Crater Texture Signet Ring with Two Black Stones" — taş adı yok (D-025 uyumlu, "Black Stones" genel ifade) |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 96 karakter; Crater/Ring/Black ×2 (sınırda) |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 |
| K20 | Açıklama standardı | GEÇTİ | Şablon bölümleri tam; RETURNS metni D-050 uyumlu; süreler tahmini |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated, Spinner No. Taş türü DOĞRULANAMADI (kaynakta yok; ilanda tür yazılmamış — doğru) |
| K23 | Bölüm | GEÇTİ | 61388624 = Statement Rings (sections.json) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 202.68×2×51.604 = 20.918,20 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 248.84×2×51.604 = 25.682,28 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "BLACK CRATER RING"; başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1 AI kapak (D-040), 3 düzenlenmemiş gerçek; 12 dosya + ambalaj = readback 13; son görsel ambalaj (D-041) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 95/100
Görsel/sadakat 28/30 (video PHOTO_MOTION −1; kapakta düz alan oranı biraz büyük + 4 YZ kökenli görsel −1) · SEO/içerik 23/25 (hikâyede yorum cümlesi −1; "brutalist/organic ring" kaynakta yok −1) · Teknik 14/15 (taş türü belirsiz −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** Taş türünü firma sahibine sor (oniks/CZ?) → açıklamaya "black cubic zirconia (CZ)" vb. (ZIP-04). Gerçek video gelirse PHOTO_MOTION ile değiştir (ZIP-03).
