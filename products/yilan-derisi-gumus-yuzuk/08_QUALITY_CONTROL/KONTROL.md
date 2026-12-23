# KONTROL.md — Yılan Derisi Yüzük / Snake Skin Ring (yilan-derisi-gumus-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-23-0600) · Tarih: 2026-12-23
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-23T06:30:44+03:00) + `backups/sheet-snapshots/urunler_2026-12-23.xlsx` (satır 184–185, stdlib XML ile salt okuma) + `00_SOURCE/website_original_tr.md`. `price_match.py` / `listing_validator.py --ring` koordinatör tarafından çalıştırıldı (GEÇTİ / 0 KALDI); fiyatlar bu QC'de Sheet Y ile elle yeniden hesaplandı.
Draft ID: **4646744397** · state draft
Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 184 (H 925 Ayar Gümüş, Y 192.79) / 185 (H Mikro Altın Kaplama, Y 229.06); A = .../yilan-derisi-gumus-yuzuk. B/C hücrelerinde sondaki "\n" (veri kirliliği, eşleşmeyi etkilemedi) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-23 snapshot satır 184/185 A dolgusu yok; registry `sheet_yellow: false` |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek "yılan derisi/snake skin" kaydı; `operations/analytics/listings_2026-12-23.json`'da yılanlı ilanlar yalnız Twin Serpent Ring ve Eve and Serpent Ring (+ Gold Plated ikizleri) — farklı tasarımlar. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Snake Skin Ring" = site EN adı; kart 09 "SNAKE SKIN RING" |
| K05 | Web açıklaması | GEÇTİ | Yılan derisi/sürüngen pulu dokusu, oksitli + parlatılmış yüzey, unisex (site EN) sadık |
| K06 | Hikâye | GEÇTİ | Deri değiştirme → yeniden doğuş/değişim/dönüşüm, "Change begins with what you leave behind" = site TR çevirisi; kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 7.5 mm = Sheet E "7.5mm"; D/F "-" → ilanda yok (doğru) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim; validator OK |
| K09 ⚑ | Ağırlık | GEÇTİ (not) | İlan + kart "9 g" = Sheet G "9 gram". Site TR "Yaklaşık 8 Gram", site EN "~6 gr / Height ~12 mm / Thickness ~1.6 mm" — D-044 gereği Sheet esas, site değerleri kullanılmamış (doğru) |
| K10 | Drive klasörü | GEÇTİ | `02_DRIVE_RAW_IMAGES/DRIVE_FILES.md`: klasör 1WIZcYeInl9YQIlHnRFtCNWix8Gv92-Uz, IMG_4050–4053 HEIC + IMG_4054.MOV; registry drive.folder_id aynı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03_real_unedited / 14_real: ZIP kutusu önünde, sivri pul sıraları bandın tamamında — 02_studio web görseliyle aynı tasarım |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 9.0 sn 608×1080 ← IMG_4054.MOV 9.48 sn 3840×2160 (kendi Drive videosu); readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero (← `10_AI_MOCKUPS/YILAN_01_HERO_AI_v1.png`, 06:27:47 → 01_hero.jpg 06:28:06) ↔ 02_studio/03/14: sivri, ortası sırtlı pul dizilimi, iç yüzeyde segmentli plakalar, oksitli koyu aralar korunmuş; yılan başı/taş eklenmemiş. Küçük sapma: kapakta pul sırası biraz fazla, bant oransal olarak gerçekten (7.5 mm) biraz geniş görünüyor |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Ürüne yazı/damga/sembol eklenmemiş; yılan gömleği yalnız sahne aksesuarı |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto (+13–15 gerçek); açıklama sonunda mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | "Snake Skin Ring, 925 Sterling Silver Reptile Scale Band, Oxidized Textured Unisex Ring" — ürün adı başta |
| K17 | Başlık ≤15 kelime | GEÇTİ | 13 kelime / 86 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | readback tags = listing.json, 13 tekil |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "unisex silver ring"/"womens silver ring" 18 |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT iskeleti: STORY, DETAILS, FINISH, SOLID GOLD ON REQUEST, PRODUCTION (garanti değil), RING SIZE GUIDE, RETURNS (iade kabul edilmez — D-050 uyumlu, iade önerisi yok), CARE, ABOUT |
| K21 ⚑ | Materyal | GEÇTİ | "Micro Gold Plated — micro gold plating over 925 sterling silver"; gerçek altın yalnız "on request" metni |
| K22 | Attributes | GEÇTİ | readback: Material Sterling silver + Gold, Gold solidity = Gold plated (14k/Solid yok); Band color Silver, Adjustable No |
| K23 | Bölüm | GEÇTİ | readback shop_section_id 61755321 = "Animal Rings" (`operations/etsy_api/templates/sections.json`) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 192.79×2×51.462 = 19.842,72 = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51.462 = 23.575,77 = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.462 (ECB 2026-12-22) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 (45 ölçü × 2 materyal, yüzük şablonu) |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Metin/kart/başlıkta başka ürün adı/SKU yok; kart 09 "SNAKE SKIN RING", 7.5 mm / 9 g |
| K29 | Görsel sırası | GEÇTİ (not) | UPLOAD_ORDER: 01 AI kapak → 02 studio → 03 gerçek düzenlenmemiş → … → 20_order_care; `etsy_draft.py` build() ambalaj fotosunu (D-041) sona ekler → readback images 15 = 14 + ambalaj. Readback yalnız sayıyı verir, sıralama yerelden doğrulanamaz |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, title/tags/section/images/video/variants/prices true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

Ek not: Registry `status` = "VISUAL_HERO_PENDING" ama `stage` ve son history kaydı "ETSY_DRAFT" (06:31) — status alanı güncellenmemiş (tutarsızlık, ZIP-00'a).

## Puan: 95/100
Görsel/sadakat 28/30 (kapakta pul sırası/bant genişliği oranı gerçekten biraz fazla −1; readback görsel sırasını doğrulamıyor −1) · SEO/içerik 23/25 ("dragon scale ring" kaynakta yok, yalnız görsel benzerlik −1; "stacking band ring" 7.5 mm bant için zayıf alaka −1) · Teknik 14/15 (registry status/stage tutarsızlığı −1; site 8 g/6 g ↔ Sheet 9 g yalnız not) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik madde KALDI yok). Yayın Samet'te (D-021).
**Düzeltme önerileri (isteğe bağlı, ZIP-04 / ZIP-00):** "dragon scale ring" → "snake skin band" veya "serpent ring"; "stacking band ring" → "textured silver band" gibi kaynağa yakın etiket; registry status alanını ETSY_DRAFT yap; Sheet B/C satır sonu karakteri firma sahibine bildirilebilir (Sheet'e yazılmaz).
