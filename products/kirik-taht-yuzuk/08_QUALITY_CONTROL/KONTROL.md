# KONTROL.md — Kırık Taht Yüzük / Broken Throne Ring (kirik-taht-yuzuk)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-26-p7) · Tarih: 2026-12-26 (QC ~21:20–21:45 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:34:59+03:00) + `backups/sheet-snapshots/urunler_2026-12-26.xlsx` (satır 220–221) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py kirik-taht-yuzuk` GEÇTİ.
Draft ID: **4649008715** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 220 (H 925 Ayar Gümüş, Y 196.09) / 221 (H Mikro Altın Kaplama, Y 229.06) |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | Snapshot dolgusu sarı değil |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry tek kayıt (ZJ-107); listings_2026-12-26.json'da "Throne" yok |
| K04 | Ürün adı | GEÇTİ | "Broken Throne Ring" = Kırık Taht |
| K05 | Web açıklaması | GEÇTİ | Site metni ("Düzgünlüğü reddeder… zaten duruşu yeter") sadık çeviri |
| K06 | Hikâye / ürün tanımı | **KALDI** | Açıklama: "sets a row of **three** small black stones" ve "row of three small black stones set in a channel". Gerçek ürün: **2 siyah taş**, üst yüz ortadan **açık yarıklı** (iki parça arasından iç taraf görünüyor) — 03_real_unedited, 13, web 04_web, 05_web (yakın kırpımla doğrulandı) |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 13 mm = Sheet E |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ | 10 g = Sheet G (site "~6 gr" — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | IMG_4274–4277.HEIC + IMG_4269.MOV |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15 aynı yüzük (köşeli yüz, yarık, 2 taş, yan diş/delik dizisi) |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 9.9 sn 608×1080 (kaynak IMG_4269.MOV); 4. sn karesi aynı yüzük |
| K13 ⚑ | Görseller ürünü temsil | **KALDI** | 01_hero (TAHT_01_HERO_AI_v1): **3 siyah taş** ve dibi kapalı dokulu kanal; gerçek üründe **2 taş** ve açık yarık. Kapak ayrıca yan delik dizisini kanal içine taşımış. Geometri + taş sayısı değişmiş → Design Lock ihlali |
| K14 ⚑ | Gravür/semboller/taş | **KALDI** | Taş sayısı değiştirilmiş (2 → 3) |
| K15 ⚑ | Etsy YZ kuralları | **KALDI** | Kapak ürünü alıcının alacağından farklı gösteriyor ("accurately reflect" ihlali). 03 düzenlenmemiş foto + beyan satırı var, filigran yok |
| K16 | SEO başlığı | **KALDI** | "…Raw Textured Ring with **Three** Black Stones…" — yanlış bilgi |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 97 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18. Not: "raw silver ring" etiketi ↔ attribute Raw = No (çelişki değil ama karışık) |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam; D-050 uyumlu |
| K21 ⚑ | Materyal | GEÇTİ | 925 / Micro Gold Plated doğru |
| K22 | Attributes | GEÇTİ | Gold solidity = Gold plated; Spinner No |
| K23 | Bölüm | GEÇTİ | 61388624 = Statement Rings |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.604 = 20.238,06 TL = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51.604 = 23.640,82 TL = readback |
| K26 ⚑ | Para birimi | GEÇTİ | TL, 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Kartlar "BROKEN THRONE RING" |
| K29 | Görsel sırası | GEÇTİ | 11 dosya + ambalaj = readback 12; 3. düzenlenmemiş; son ambalaj |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true |
| K31 ⚑ | Yayın onayı | UYGULANAMAZ | Kritik KALDI → yayın onayına gönderilmez |

## Puan: 78/100
Görsel/sadakat 18/30 (kapakta taş sayısı 3 ≠ 2 ve kapalı kanal −12) · SEO/içerik 18/25 (başlık + açıklama "three stones" yanlış −6; "raw silver ring" −1) · Teknik 14/15 · Fiyat/varyant 20/20 · Taslak/politika 8/10 (yanıltıcı kapak −2)

**Sonuç:** FAIL / REVISION_REQUIRED (kritik: ürün sadakati K13/K14/K15). Yayın yok.
**Geri gönderilen departmanlar ve düzeltmeler:**
1. ZIP-03: 01_hero'yu yeniden üret (2 taş, ortadan açık yarık, gerçek referans 03/13 + web 05) veya kapağı geçici olarak web/gerçek görselle değiştir; yan yana sadakat kontrolü (≤3 deneme).
2. ZIP-04: Başlık "…Raw Textured Ring with Two Black Stones…" ; açıklama "a pair of small black stones set in an open split top" vb. Yeni listing.json → validator.
3. ZIP-06: Taslak 4649008715'e başlık/açıklama/kapak yazımı — ETSY_LIVE_LOCK + geri okuma (DRAFT_READBACK yenilenir), sonra QC tekrar.
