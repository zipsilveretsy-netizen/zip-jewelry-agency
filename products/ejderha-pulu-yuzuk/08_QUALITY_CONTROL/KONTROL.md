# KONTROL.md — Ejderha Pulu Yüzük / Dragon Scale Ring (ejderha-pulu-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-26-p7) · Tarih: 2026-12-26 (QC ~21:20–21:45 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:58:54+03:00) + `backups/sheet-snapshots/urunler_2026-12-26.xlsx` (satır 228–229) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py ejderha-pulu-yuzuk` GEÇTİ.
Draft ID: **4649014522** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 228 (H 925 Ayar Gümüş, Y 196.09) / 229 (H Mikro Altın Kaplama, Y 229.06) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | Snapshot dolgusu sarı değil |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry ZJ-111. Benzer ürünlerle görsel kıyas: Ejderha Derisi (ZJ-110, satır 226–227, aynı partide) — raysız, bandı saran üst üste pullar → farklı; canlı Snake Skin Ring (yilan-derisi-gumus-yuzuk) — raysız tam pul bant → farklı; Ejderha Yüzüğü (ZJ-033) farklı. Not: aynı partide iki "dragon scale/skin" yüzük → iç rekabet etiketlerine dikkat |
| K04 | Ürün adı | GEÇTİ | "Dragon Scale Ring" = sitenin EN adı |
| K05 | Web açıklaması | GEÇTİ | Site EN/TR metni (güç, kararlılık, antik sırlar; zırh gibi pullar; koruyucu güç, cesaret, ölümsüzlük) sadık |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 8 mm = Sheet E "8mm" (site "Yükseklik ~8 mm, Kalınlık ~2.50 mm" — Sheet esas; kalınlık kullanılmamış) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ | 10 g = Sheet G = site ~10 gr |
| K10 | Drive klasörü | GEÇTİ | IMG_4255–4257.HEIC (video yok) |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14: orta pul sırtı, yanlara eğimli küçük pullar, oksitli kanal, iki parlak ray, düz iç yüzey |
| K12 ⚑ | Gerçek video | GEÇTİ (not) | Drive'da video yok → PHOTO_MOTION 9.0 sn 1080×1080 (D-012); 4. sn karesi aynı yüzük |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero (v2; v1 orta sırt yok diye RED edilmiş) ↔ 03/13 + web 07/08: orta sivri pul sırtı, yan pullar, iki parlak ray, oksit kanal, düz parlak iç yüzey korunmuş. Kapakta pullar gerçekten daha iri/az sayıda; kabul edilebilir. 14_real'de pul uçlarında sarımsı ton — ışık mı kaplama mı DOĞRULANAMADI. Web 04/05/06 3D render görünümlü (site görseli) |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Eklenen yazı/damga/taş yok |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş + 13/14; beyan satırı var; site görsellerinde filigran yok |
| K16 | SEO başlığı | GEÇTİ | "Dragon Scale Ring, 925 Sterling Silver Armor Scale Band Ring with Polished Rails, Dragon Ring" |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 93 karakter (Ring ×3 — LISTING_PROMPT "aynı kelime en fazla 2" sınırını aşıyor, küçük) |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam; D-050 uyumlu |
| K21 ⚑ | Materyal | GEÇTİ | 925 / Micro Gold Plated doğru |
| K22 | Attributes | GEÇTİ (not) | Gold solidity = Gold plated; **Spinner = No** ↔ etiket **"spinner style ring"** — yüzük dönen (spinner) değil, kaynakta yok → yanıltıcı etiket |
| K23 | Bölüm | GEÇTİ | 61388194 = Mythology Rings |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.604 = 20.238,06 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51.604 = 23.640,82 TL = readback |
| K26 ⚑ | Para birimi | GEÇTİ | TL, 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "DRAGON SCALE RING" |
| K29 | Görsel sırası | GEÇTİ | 13 dosya + ambalaj = readback 14; 3. düzenlenmemiş; son ambalaj |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021 |

## Puan: 93/100
Görsel/sadakat 28/30 (PHOTO_MOTION −1; kapakta pul yoğunluğu düşük −1) · SEO/içerik 21/25 ("spinner style ring" yanıltıcı −2; "unisex ring" kaynakta yok −1; başlıkta Ring ×3 −1) · Teknik 14/15 (14_real ton belirsiz −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (yayından önce önerilir):** "spinner style ring" etiketini kaldır → "dragon band ring" / "scale texture ring" vb. (ZIP-04; taslak yazımı ZIP-06, kilitle). İsteğe bağlı: başlıktaki 3. "Ring"i azalt.
