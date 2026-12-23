# KONTROL.md — Mızrak Yüzük / Spear Ring (mizrak-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-23-0600) · Tarih: 2026-12-23
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T06:29:02+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 182–183, XML salt okuma) + `00_SOURCE/website_original_tr.md`. Araçlar: `price_match.py` GEÇTİ ve `listing_validator.py --ring` 0 KALDI (koordinatör koşusu; QC fiyatları Sheet Y'den elle yeniden hesapladı).
Draft ID: **4646734760** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 182 (925 Ayar Gümüş, Y 196.09) / 183 (Mikro Altın Kaplama, Y 235.65); A = .../mizrak-yuzuk |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot A182/A183 dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek ZJ-088 kaydı; `operations/analytics/listings_2026-12-23.json`'da "Spear" başlıklı ilan yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Spear Ring" (kart + başlık + açıklama) |
| K05 | Web açıklaması | GEÇTİ | "Hedefe gitmenin sembolü", "dolambaç için değil, sonuca ulaşmak için", "Hedef belliyse yol uzamaz" sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok (açıklamada) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 8.5 mm = Sheet E182/E183 "8.5mm"; D/F "-" kullanılmamış |
| K08 ⚑ | Birimler | GEÇTİ | mm / g, çift birim yok (validator OK) |
| K09 ⚑ | Ağırlık | GEÇTİ | İlan + 09_details "10 g" = Sheet G "10 gram"; sitede ağırlık yok |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4046–4048.HEIC + IMG_4049.MOV, folder 1E2Tvmo… = registry drive.folder_id |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited / 13 / 14: dövme mızrak ucu, X-sargı + tel sargılı sap, kumlu koyu kanal, iki parlak ray |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 9.0 sn 608×1080 (kaynak IMG_4049.MOV 3840×2160); 4. sn karesi: aynı yüzük, parke taşı zemin; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (= MIZRAK_01_HERO_AI_v1.png) ↔ refs/ref1–3 + 03: dövme yüzeyli kanatlı uç, X bağ + sarmal tel sargı, uzunlamasına çubuklu sap, arka uçtaki dövme parça, kumlu kanal, iki yükseltilmiş parlak ray, düz iç yüzey korunmuş |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne eklenen damga/yazı/taş yok; sahnedeki demir mızrak ucu, zincir zırh, deri kemer dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada; açıklama sonunda mockup beyan satırı var |
| K16 | SEO başlığı | GEÇTİ (not) | "Warrior" kaynakta yok ama mızrak temasıyla uyumlu; "for Men" kaynakta var ("erkek yüzük kategorisi") |
| K17 | Başlık ≤15 kelime | GEÇTİ | 14 kelime / 88 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; RETURNS & CANCELLATIONS şablon metni — iade önermiyor (D-050 uyumlu); teslim süreleri "estimates, not guarantees" |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated ("micro gold plating over 925 sterling silver"); gerçek altın yalnız "on request" metni |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated (D-034); 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61542697 = "Symbolic Rings" (`operations/etsy_api/templates/sections.json`) = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.462 = 20.182,37 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 235.65×2×51.462 = 24.254,04 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09_details / 20_order_care "SPEAR RING"; açıklama/etiketlerde başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ (not) | 1. AI kapak (D-040), 3. düzenlenmemiş gerçek foto; 12 dosya + ambalaj = readback images 13 (D-041). UPLOAD_ORDER.json `order` ile `manifest` sırası farklı (09/11 ↔ 13/14); yüklenen gerçek sıra yerelden doğrulanamadı |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 95/100
Görsel/sadakat 29/30 (04–07 site görselleri kutu/el sahneleri; gerçek foto mu AI mı yerelden ayırt edilemedi −1) · SEO/içerik 22/25 ("viking style ring" kaynakta desteklenmeyen stil/köken çağrışımı −2; "arrow ring" — ürün kaynağa göre mızrak, görsel olarak ok ucuna benzese de tema dışı −1) · Teknik 14/15 (registry `status` hâlâ VISUAL_HERO_PENDING, `stage`/history ETSY_DRAFT — tutarsız −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** "viking style ring" → örn. "spear motif ring" / "hammered ring"; "arrow ring" → "spear band ring" (ZIP-04; taslak düzenlemesi Etsy yazması gerektirir, kilitle yapılır); registry `status` alanını eşitlemek (ZIP-00); UPLOAD_ORDER.json `order`/`manifest` sırasını tekleştirmek (ZIP-06).
