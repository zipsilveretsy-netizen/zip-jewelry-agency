# KONTROL.md — Viking Mühür Yüzüğü / Viking Signet Ring (viking-muhur-yuzugu)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01 ek üretim, parti extra-2026-12-26-p7) · Tarih: 2026-12-26 (QC ~21:36 İstanbul)
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:40:46+03:00) + `backups/sheet-snapshots/urunler_2026-12-26.xlsx` (satır 222–223, XML salt okuma) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.604, ECB 2026-12-24). Araçlar: `listing_validator.py --ring` 8/8 GEÇTİ, `price_match.py viking-muhur-yuzugu` GEÇTİ (QC ayrıca Sheet Y'den elle hesapladı). Görseller Read ile açılıp gerçek fotolarla (Valknut yakın kırpım) yan yana karşılaştırıldı.
Draft ID: **4649012073** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Sheet 222 (H 925 Ayar Gümüş, Y 192.79) / 223 (H Mikro Altın Kaplama, Y 229.06); A = .../viking-muhur-yuzugu |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 12-26 snapshot A222/A223 stil s24 = dolgu yok; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry'de tek kayıt (ZJ-108). Benzerler farklı ürün: viking-kurukafa-yuzugu (kurukafa+balta), canlı "Ragnarok Viking Ring" (Helm of Awe), "Valkyrie Ring". Valknut yalnız bu ilanda. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | "Viking Signet Ring" = site EN adı; kartlar tutarlı |
| K05 | Web açıklaması | GEÇTİ | Valknut, Odin ve savaşçı ruhu, yanlarda Viking düğüm motifleri, "cesur ve tarihi dokunuş" — sadık çeviri |
| K06 | Hikâye | GEÇTİ | "three interlocked triangles" Valknut'un genel tanımı, kaynakla çelişmez; kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler | GEÇTİ (not) | Width 11 mm = Sheet E222/E223 "11mm". Site "Yükseklik ~7 mm, Kalınlık ~2 mm" — Sheet esas, doğru |
| K08 ⚑ | Birimler | GEÇTİ | mm / g |
| K09 ⚑ | Ağırlık | GEÇTİ | "approx. 9 g" + 09_details "9 g" = Sheet G "9 gram" (site ~10 g — Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md: IMG_4270–4272.HEIC (klasör 1Vl5m3Nw…); Drive'da video yok |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03 / 13 / 14: yastık/fıçı biçimli mühür yüzünde ışınsal zemin üzerinde kabartma Valknut, iki omuzda düğüm örgüsü, çift sırtlı çerçeve |
| K12 ⚑ | Gerçek video | GEÇTİ (not) | Drive'da video yok → video_etsy.mp4 PHOTO_MOTION (gerçek fotolardan, 9.0 sn 1080×1080 h264) — D-012 / V4 izinli; 1/6. sn kareleri aynı gerçek yüzük; readback videos=1 |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ (not) | 01_hero = VIKING_01_HERO_AI_**v2**.png (fark 0.10; v1 "kurukafalı yanlış ürün" olarak reddedilmiş, kullanılmıyor — doğrulandı). v2 ↔ 03: Valknut, ışınsal zemin, omuz düğüm örgüsü, çerçeve korunmuş. Kapak yüz çerçevesinin 4 köşesinde yuvarlak boncuk/perçin var — site render'ında (02) da var, gerçek fotoda (03 yakın kırpım) seçilemiyor → DOĞRULANAMADI (küçük). Yüz kapakta biraz daha dikdörtgen |
| K14 ⚑ | Gravür/semboller | GEÇTİ | Valknut üç iç içe üçgen olarak korunmuş; eklenmiş yazı/rün/damga/taş/filigran yok. Sahnedeki arka plan flama düğüm deseni dekor |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ | 03 düzenlenmemiş gerçek foto 3. sırada + 13/14 gerçek; mockup beyan satırı var. 02 tek site görseli 3B render (D-011 WEBSITE_IMAGE) |
| K16 | SEO başlığı | GEÇTİ (not) | Başlık "…for Men" ve etiketler "mens signet ring", "gift for him" kaynakta yok (cinsiyet ifadesi yok). "celtic knot ring" — kaynak "Viking düğüm motifleri" der; görsel olarak örgü desen, kabul edilebilir ama Kelt/Viking karışıyor. "odin ring", "warrior ring" kaynakta destekli |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 92 karakter |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun 18 ("viking signet ring") |
| K20 | Açıklama standardı | GEÇTİ | LISTING_PROMPT bölümleri tam; D-050 uyumlu; süreler tahmini |
| K21 ⚑ | Materyal | GEÇTİ | 925 Sterling Silver / Micro Gold Plated; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | readback: Material multi Sterling silver + Gold, Gold solidity = Gold plated |
| K23 | Bölüm | GEÇTİ | shop_section_id 61339250 = "Historical Rings" = listing.json + registry (Mythology Rings da olabilirdi; site "Viking dönemi esintili" → Historical savunulabilir) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 192.79×2×51.604 = 19.897,47 TL = readback = price_match |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 229.06×2×51.604 = 23.640,82 TL = readback; gümüş < altın |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.604 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants 90 |
| K28 ⚑ | Kalıntı yok | GEÇTİ | 09/11/20 kartlar "VIKING SIGNET RING"; kurukafa/başka ürün izi yok (v1 kapak hariç tutulmuş) |
| K29 | Görsel sırası | GEÇTİ | 1. AI kapak, 3. düzenlenmemiş gerçek foto; 8 dosya + ambalaj = readback images 9 (D-041). `order` = `manifest`. Görsel sayısı düşük (yalnız 3 gerçek foto, 1 site görseli) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | readback state draft, all_ok true, tüm checks true |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 93/100
Görsel/sadakat 28/30 (kapakta köşe boncukları gerçekte doğrulanamadı + yüz oranı −1; toplam 9 görsel, açı çeşitliliği düşük −1) · SEO/içerik 22/25 ("for Men" başlıkta + "mens signet ring"/"gift for him" kaynakta yok −2; "celtic knot ring" Kelt/Viking karışımı −1) · Teknik 14/15 (site ~7 mm / ~10 g ↔ Sheet 11 mm / 9 g — Sheet esas, teyit −1) · Fiyat/varyant 20/20 · Taslak/politika 9/10 (Valknut bazı nefret sembolü veri tabanlarında "kötüye kullanılan" sembol olarak listelenir; Etsy'de yaygın satılan Norse motifi, ilan metni tarafsız — düşük risk −1)

**Sonuç:** READY_FOR_APPROVAL (kritik hata yok). Samet elle yayınlar (D-021).
**Düzeltme önerileri (isteğe bağlı):** Başlıktan "for Men" çıkarılabilir ("…Norse Knotwork Band, Viking Jewelry"); "celtic knot ring" → "viking knot ring" (ZIP-04; Etsy yazması → ETSY_LIVE_LOCK). Kapak köşe boncukları için Samet görsel teyidi. Site↔Sheet ölçü farkı firma sahibine (OPEN_QUESTIONS adayı).
