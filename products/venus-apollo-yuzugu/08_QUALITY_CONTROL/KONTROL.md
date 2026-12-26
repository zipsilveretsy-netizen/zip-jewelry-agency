# KONTROL.md — Venus ve Apollo Yüzüğü / Venus & Apollo Ring (venus-apollo-yuzugu)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-26-p7) · Tarih: 2026-12-26 (QC ~21:36 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:23:14+03:00) + `backups/sheet-snapshots/urunler_2026-12-26.xlsx` (satır 216–217, XML salt okuma) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py venus-apollo-yuzugu` GEÇTİ (QC ayrıca Sheet Y'den elle hesapladı). Görseller Read ile açılıp gerçek fotolarla (yakın kırpım) yan yana karşılaştırıldı.
Draft ID: **4649002249** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 216 (H 925 Ayar Gümüş, Y 196.09) / 217 (H Mikro Altın Kaplama, Y 229.06); A = .../venus-apollo-yuzugu |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-26 snapshot A216/A217 stil s24 = dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-105); `listings_2026-12-26.json`'da Venus/Apollo ilanı yok; products/ altında benzer klasör yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Venus & Apollo Ring" (site EN "Venus and Apollo Ring"); başlık/açıklama/kartlar tutarlı |
| K05 | Web açıklaması | GEÇTİ | Venus güzellik/arzu, Apollo güneş/müzik/kehanet, "gece ile gündüz, tutku ile mantık", altın kabartmalar + pürüzlü gümüş yüzey — sadık çeviri |
| K06 | Hikâye | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ (not) | Width 9 mm = Sheet E216/E217 "9mm". Site "Yükseklik ~7 mm, Kalınlık ~2 mm" — Sheet esas, doğru |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ | "approx. 10 g" + 09_details "10 g" = Sheet G "10 gram" (site ~7 g — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4284–4288.HEIC (klasör 1-d6WwM_…); Drive'da video yok |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03 / 13–16: pürüzlü oksitli gümüş bant, koyu zeminli yuvarlak madalyonlarda altın tonlu Venus (önden) ve Apollo (bukleli, profil/üç çeyrek) kabartmaları |
| K12 ⚑ | Gerçek video | GEÇTİ (not) | Drive'da video yok → video_etsy.mp4 PHOTO_MOTION (gerçek fotolardan, 12.0 sn 1080×1080 h264) — D-012 / V4 §PHOTO_MOTION izinli; 1/6/10. sn kareleri aynı gerçek yüzük; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (= VENUS_01_HERO_AI_v1.png, fark 0.09) ↔ 03/13/14 yakın kırpım: iki tonlu yapı, dokulu bant, koyu madalyon zemini, Venus yüzü + Apollo bukleleri korunmuş. Kapak ve site render'ları bandı gerçekteki 9 mm'den biraz daha geniş/kalın gösteriyor (oran) — kritik değil |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Figürler doğru tanrılar (Venus kadın yüzü, Apollo bukleli erkek profili); eklenmiş yazı/damga/taş/filigran yok (köşe kırpımları kontrol edildi). Sahnedeki altın yaprak dalı dekor, yüzüğe eklenmemiş |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada + 13–16 gerçek; açıklama sonunda mockup beyan satırı var. 02, 04–08 site görselleri (D-011 WEBSITE_IMAGE); render görünümlü, gerçek/YZ ayrımı yerelden doğrulanamadı |
| K16 | SEO başlığı | GEÇTİ (not) | Ürünü doğru tanımlıyor. Etiketler: "coin portrait ring" (madalyon, sikke değil), "gift for couple", "unisex ring", "mens/womens silver ring" kaynakta yok (cinsiyet/çift ifadesi yok). "greek god ring" — Apollo Yunan-Roma ortak, kabul. Başlıkta "Gold Plated God Portraits" gümüş varyant için doğru (kabartmalar altın tonlu) ama gold twin ilanı açılınca ayrım dikkat ister |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 96 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 ("textured band ring", "coin portrait ring", "womens silver ring") |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; D-050 uyumlu iade metni; süreler tahmini |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; kabartmalar "micro gold plated portrait reliefs" (kaynak "altın kabartmalar" — gerçek altın iddiası yok, doğru); gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated; 14k/Solid yok |
| K23 | Bölüm | GEÇTİ | shop_section_id 61388194 = "Mythology Rings" = listing.json + registry |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 196.09×2×51.604 = 20.238,06 TL = readback = price_match |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51.604 = 23.640,82 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09/11/20 kartlar "VENUS & APOLLO RING"; başka ürün adı yok |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak, 3. düzenlenmemiş gerçek foto; 15 dosya + ambalaj = readback images 16 (D-041). `order` = `manifest` |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 96/100
Görsel/sadakat 29/30 (kapak + site render'larında bant genişliği/kalınlığı gerçek 9 mm'den iri −1) · SEO/içerik 23/25 ("coin portrait ring" yanlış tanım −1; "gift for couple"/"unisex"/"mens/womens" kaynakta yok −1) · Teknik 14/15 (site 7 mm / 7 g ↔ Sheet 9 mm / 10 g — Sheet esas, teyit gerekli −1) · Fiyat/varyant 20/20 · Taslak/politika 10/10 (Roma/Yunan mitolojisi kamu malı; IP riski yok)

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** "coin portrait ring" → "medallion ring"; "gift for couple" → "mythology gift" (ZIP-04; Etsy yazması → ETSY_LIVE_LOCK). Site↔Sheet ölçü farkı firma sahibine (OPEN_QUESTIONS adayı). Drive'a gerçek video eklenirse PHOTO_MOTION yerine REAL_VIDEO tercih edilmeli.
