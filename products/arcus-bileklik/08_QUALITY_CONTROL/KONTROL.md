# KONTROL.md — Arcus Bileklik / Arcus Cuff Bracelet (arcus-bileklik)
Kontrol eden: ZIP-05 bağımsız QC (ZIP-TASK-02, koşu 2026-12-29-qc, alt ajan; hazırlayan oturum değil) · Hazırlayan(lar): ZIP-00 / ZIP-06 (ZIP-TASK-01, parti 2026-12-29-0600) · Tarih: 2026-12-29
Yöntem (D-028): Etsy/Chrome/API/Sheet/Drive'a girilmedi. Kaynak: yerel paket + `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-29T06:31:49+03:00) + `backups/sheet-snapshots/urunler_2026-12-29.xlsx` (satır 230–231, zip/XML salt okuma, dolgu dahil) + `00_SOURCE/website_original_tr.md` + `operations/FX_RATE.json` (51.648, ECB 2026-12-28) + `operations/etsy_api/templates/cuff_inventory.json` / `sections.json` + `operations/analytics/listings_2026-12-29.json`. Araçlar: `listing_validator.py` (bayraksız — bileklik/kelepçe için ayrı bayrak yok; `--ring` yalnız yüzük) 8/8 GEÇTİ; `price_match.py arcus-bileklik` GEÇTİ. Video karesi ffmpeg ile çıkarılıp görsel kontrol edildi.
Draft ID: **4650747607** · Durumlar: GEÇTİ · KALDI · UYGULANAMAZ · ONAY BEKLİYOR   (⚑ = kritik)

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | Snapshot 230 (H 925 Ayar Gümüş, C "Arcus Bileklik-925", Y 469.74) / 231 (H Mikro Altın Kaplama, C "Arcus Bileklik-gold", Y 608.22); A = .../arcus-bileklik-1 |
| K02 ⚑ | Sarı işaretli değil | GEÇTİ | 230–231 A–Z dolgu {yok, FFEFEFEF, FFFFFFFF}; FFFFFF00 yok (229 sarı — farklı ürün) |
| K03 ⚑ | Mükerrer kontrolü | GEÇTİ (yerel) | Registry tek kayıt (ZJ-112); `listings_2026-12-29.json`'da "Arcus"/kelepçe başlığı yok. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı | GEÇTİ | Arcus Bileklik → "Arcus Cuff Bracelet" (site EN "Arcus Bracelet"; açık uçlu form nedeniyle "Cuff" doğru); 09_details kartı "ARCUS CUFF BRACELET" |
| K05 | Web açıklaması | GEÇTİ | THE STORY = site EN metninin sadık özeti ("minimalist yet striking… single-piece… thick, sturdy") |
| K06 | Hikâye (kaynak dışı iddia yok) | GEÇTİ | Ek tarih/mitoloji/sertifika iddiası yok. Motif tarifi (haç, fleur-de-lis) kaynak metinde değil, gerçek fotodan — aşağıda K14 |
| K07 ⚑ | Teknik ölçüler | GEÇTİ | Width 12.5 mm = Sheet E "12.5mm"; D/F "-" kullanılmamış. Not: site "Yükseklik ~11 mm, Kalınlık ~3 mm" diyor — Sheet esas (LISTING_PROMPT §2, D-044); fark firma sahibine sorulabilir (aşağıda) |
| K08 ⚑ | Birimler | GEÇTİ | mm / g tek birim; boylar "19 cm / 7.5 in" (D-057 inç ile — çift birim değil, karar gereği) |
| K09 ⚑ | Ağırlık | GEÇTİ | 45 g = Sheet G "45 gram" (açıklama "approx. 45 g", kart "45 g") |
| K10 | Drive klasörü | GEÇTİ | DRIVE_FILES.md klasör 1ZvAc-Vf…; IMG_4374–4378.HEIC + IMG_4380.MOV, sha256 kayıtlı; registry drive.folder_id aynı |
| K11 ⚑ | Gerçek fotolar doğru ürün | GEÇTİ | 03/13/14/15/16 incelendi: halkalar içinde haçlar + aralarda fleur-de-lis, iki yanda parlak yükseltilmiş kenar, açık uçlu kelepçe — web render 02/04/05/06 ile aynı ürün |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12.0 sn, 608×1080 (IMG_4380.MOV kırpması); 4. sn karesi = aynı kelepçe, eldivenli el |
| K13 ⚑ | Görseller ürünü temsil | GEÇTİ | 01_hero (AI_MOCKUP, ARCUS_01_HERO_AI_v1) ↔ 03/13/15: halka-içi haç zinciri, haç kolları arasında bağlantı çubukları, üçgen alanlarda fleur-de-lis, iki parlak kenar, iç kenarda ince boncuk/örgü hattı (15_real'de görülüyor), açık uç geometrisi korunmuş; altın yok |
| K14 ⚑ | Gravür/semboller | GEÇTİ | **Fleur-de-lis iddiası doğrulandı** — 13_real ve 16_real'de haç halkaları arasında net fleur-de-lis motifleri var. Ürüne olmayan yazı/damga/taş eklenmemiş (kapak, kartlar) |
| K15 ⚑ | Etsy YZ kuralları | GEÇTİ (not) | 03 düzenlenmemiş gerçek foto + 13–16 (toplam 5 gerçek); açıklama sonunda dijital mockup beyanı var; filigran/logo yok. Not: 02/04/05/06 site 3B render'ları (SOURCE_URLS "doğrulanmadı") → kapakla birlikte 5 render/YZ kökenli görsel. 16_real'de üçüncü taraf saat markası (SEIKO) okunuyor — küçük risk, düzenlenmemiş foto olduğundan dokunulmadı |
| K16 | SEO başlığı | GEÇTİ (not) | "Arcus Cuff Bracelet, 925 Sterling Silver Open Cuff with Gothic Cross Pattern, Mens Statement Cuff" — ad başta, materyal, motif. "Mens" kaynakta yok (IB-021) |
| K17 | Başlık ≤15 kelime | GEÇTİ | validator: 15 kelime / 97 karakter (sınırda) |
| K18 ⚑ | 13 etiket | GEÇTİ | 13 benzersiz; readback tags = listing.json birebir |
| K19 ⚑ | Etiket ≤20 kr. | GEÇTİ | en uzun "mens cuff bracelet" 18 |
| K20 | Açıklama standardı | GEÇTİ | Bölümler tam (validator); BRACELET SIZE yerine "CUFF SIZE" (D-057: kelepçeye +1 cm/D-039 uygulanmaz — doğru); RETURNS D-050 uyumlu, ring→piece/size uyarlanmış; süreler "estimate, not guarantee" |
| K21 ⚑ | Materyal (Micro Gold ≠ gold) | GEÇTİ | "micro gold plating over 925 sterling silver"; solid gold yalnız "on request"; 10 dil çeviride de kaplama ifadesi |
| K22 | Attributes | GEÇTİ | readback: Material multi = Sterling silver + Gold, **Gold solidity = Gold plated** (gerçek altın beyanı yok); kategori Cuff Bracelets 1198 (cuff_properties.json notu, D-057) |
| K23 | Bölüm | GEÇTİ | shop_section_id 61973228 = **Gothic Bracelets** (sections.json) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 469.74 × 2 × 51.648 = 48.522,2611 → **48.522,26 TL** = readback 48522.26 |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 608.22 × 2 × 51.648 = 62.826,6931 → **62.826,69 TL** = readback 62826.69; gümüş < altın ✓ |
| K26 ⚑ | Para birimi | GEÇTİ | TL (D-019), kur 51.648 (alındı 06:12, <36 sa) |
| K27 ⚑ | Varyant yapısı | GEÇTİ | readback variants=6 = 3 boy (S 19 / M 20 / L 21 cm, inç ile) × 2 materyal (925 Sterling Silver, Micro Gold Plated) — D-057/A-085 ile birebir; cuff_inventory: price_on_property=[513] (yalnız materyale göre fiyat), her materyal tek fiyat. Yeni API taslağı → önce/sonra kıyası uygulanmaz. Not: readback boy değer adlarını listelemiyor; şablondan doğrulandı |
| K28 ⚑ | Kalıntı yok | GEÇTİ | Yeni API taslağı (kopya değil). Başlık/etiket/bölüm/fiyat bu ürüne ait; kartlar "ARCUS CUFF BRACELET"; çeviri dosyasında (operations/translations/work/4650747607.json) başka ürün adı yok. `cuff_listing.json` şablonu Valkyrie Ring kaydından — readback başlık/etiket doğru, ama açıklama readback'te yok (bkz. K30 notu) |
| K29 | Görsel sırası | GEÇTİ (not) | 01 AI kapak (D-040) → 02 → 03 gerçek düzenlenmemiş → web → kartlar → gerçek → 20 order_care; UPLOAD_ORDER 13 + ambalaj = readback images 14 (D-041 son görsel ambalaj — dosya yerelde yok, görsel olarak DOĞRULANAMADI) |
| K30 ⚑ | Taslak kaydı | GEÇTİ | state draft, all_ok true, tüm checks true (images 14, video 1, variants 6, prices). Not: readback açıklama metnini ve SKU'yu içermiyor (cuff_inventory şablonunda sku "" — SKU boş kalmış olabilir) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | D-021: Samet elle yayınlar |

## Puan: 94/100
- Görsel/sadakat **28/30** — kapak sadık, fleur-de-lis doğru; −1 ambalaj görseli yerelde doğrulanamadı; −1 render/YZ kökenli 5 görsel + 16_real'de görünen üçüncü taraf saat markası
- SEO/içerik **23/25** — −1 kaynakta olmayan alıcı çağrışımı ("Mens" başlıkta + "mens cuff bracelet", "mens bracelet", "gift for him"; IB-021 tekrarı); −1 "silver bangle" etiketi açık uçlu kelepçe için teknik olarak isabetsiz (bangle = kapalı halka); fırsat: "fleur de lis" etiketi yok (DE çeviride "lilie armband" var)
- Teknik **14/15** — −1 açıklama metni ve SKU readback'te yok (yalnız yerel listing.json ile doğrulandı); site ölçüsü (~11 mm) ↔ Sheet 12.5 mm farkı not
- Fiyat/varyant **20/20**
- Taslak/politika **9/10** — −1 SKU alanı doğrulanamadı (şablonda boş)

**Sonuç:** READY_FOR_APPROVAL (≥90, kritik hata yok). Samet elle yayınlar (D-021); yayından önce panelde SKU'ların `Arcus Bileklik-925` / `Arcus Bileklik-gold` olduğuna bakılması önerilir.
**Düzeltme önerileri (isteğe bağlı, yayını engellemez):**
1. ZIP-04: "silver bangle" → "fleur de lis cuff" (veya benzeri kaynak/fotoya dayalı etiket); "mens" ifadelerinden en az biri nötr bir ifadeyle değiştirilebilir (IB-021).
2. ZIP-06: readback'e description karşılaştırması + SKU alanı eklensin (IB-022c); SKU boşsa H sütununa göre doldurulsun.
3. ZIP-00: registry `data_issues` içindeki eski "cuff ↔ chain&link uyuşmazlığı" notu D-057 ile kapandı — güncellensin.
4. Firma sahibine (isteğe bağlı): site "Yükseklik ~11 mm" ↔ Sheet "Genişlik 12.5 mm" — hangisi doğru bant genişliği?
