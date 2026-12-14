# KONTROL.md — Fırtına Çiçeği Yüzük / Stormflower Ring (firtina-cicegi-yuzuk)
Kontrol eden: ZIP-05 ZIP-TASK-02 bağımsız alt-ajan · Hazırlayan(lar): ZIP-00 (ek p4) + ZIP-06 (API taslak, p4b genişlik güncellemesi) · Tarih: 2026-12-14
Etsy: Draft [4640085456](https://www.etsy.com/your/shops/me/listing-editor/edit/4640085456) · Mod: D-028 (Etsy'ye/Chrome'a girilmedi; yerel paket + `DRAFT_READBACK.json` 18:36:20, `.bak` 18:21:55)
Puan: **90/100** (görsel 26/30 · SEO 22/25 · teknik 12/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **GEÇTİ (sınırda) → READY_FOR_APPROVAL (A-030)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | sheet_rows 114–115, SKU Fırtına Çiçeği Yüzük-925/-gold; price_match GEÇTİ |
| K02 ⚑ | Sarı değil | GEÇTİ | Registry ETSY_DRAFT (D-020) |
| K03 ⚑ | Mükerrer yok | GEÇTİ | API 64 aktif, başlık/SKU eşleşmesi yok (registry 17:55) |
| K04 | Ürün adı | GEÇTİ | Stormflower Ring = site EN adı |
| K05 | Web açıklaması | GEÇTİ | 00_SOURCE çevirisi |
| K06 | Hikâye | GEÇTİ | Yaprak/dal, mistik, parlak mavi taş — kaynakla aynı; taş türü uydurulmamış ("stone type not specified") |
| K07 ⚑ | Ölçüler | GEÇTİ (koşullu) | Sheet "14m" (birim hatalı) → 14 mm, kaynak: Samet doğrulaması 2026-12-14 (yalnız PRODUCT_REGISTRY history 18:40:28 + data_issues "ÇÖZÜLDÜ" ve TASK-01 p4 raporu; DECISIONS/OPEN_QUESTIONS'ta kayıt yok). Açıklama "Width: 14 mm" + 09 kartı "14 mm" uyumlu. Uyarı: ince gövdeli yüzükte 14 mm taş başlığı ölçüsü olabilir; "Width" müşteriye bant genişliği gibi okunabilir |
| K08 ⚑ | Birim | GEÇTİ | mm / g; "14m" ilana taşınmamış |
| K09 ⚑ | Ağırlık | GEÇTİ | 9 g = Sheet (site ~8 gr; Sheet esas) |
| K10 | Drive klasörü | GEÇTİ | IMG_3671–3674 + IMG_3675.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited + 14_real: yuvarlak mavi taş, 4 tırnak, yuva biçimli sargı başlık, gövdede yaprak/dal |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 (3,3 MB); readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO ↔ 03/14 gerçek ↔ web: yuva (kuş yuvası) biçimli tel sargılı başlık, 4 tırnak, omuzda tek yaprak, gövde boyunca yaprak-dal korunmuş. Farklar: AI'da taş görece **daha büyük ve daha doygun/parlak mavi**, tırnaklar daha kalın-yuvarlak, gövdedeki yapraklar daha iri ve seyrek, araya tomurcuk/boncuk benzeri çıkıntılar eklenmiş gibi (gerçekte daha ince, sık yaprak). Kritik değil (−4) |
| K14 ⚑ | Sembol/taş | GEÇTİ | Taş rengi/kesimi (yuvarlak faset) korunmuş; ekstra yazı/damga yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13 + 14 + 15 gerçek foto; mockup beyanı var |
| K16 | SEO başlığı | GEÇTİ | 98 karakter |
| K17 | ≤15 kelime | GEÇTİ | 15 (sınırda) |
| K18 ⚑ | 13 etiket | GEÇTİ | readback = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` OK; "gift for her" + "unisex" birlikte (küçük tutarsızlık), "fantasy jewelry" kaynakta yok (−1); 14 mm'nin neyi ölçtüğü belirsiz (−2) |
| K21 ⚑ | Materyal | GEÇTİ | Micro Gold Plated over 925; gerçek altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi + Gold solidity=Gold plated; Gemstone boş (taş türü doğrulanmadı — doğru); Solid/14k yok |
| K23 | Bölüm | GEÇTİ | Statement Rings (61388624) = readback |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 19.745,42 TL = 192,80×2×51,207 = readback |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 23.796,92 TL = 232,36×2×51,207 = readback |
| K26 ⚑ | Para birimi | GEÇTİ | TL, D-019 |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant (güncelleme sonrası da) |
| K28 ⚑ | Kalıntı | GEÇTİ | Başka ürün adı yok; eski görseller silinip yeniden yüklenmiş, sayı 15 (20 sınırı hatası düzeltilmiş) |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 14 + ambalaj = 15 = readback; registry: 1. AI kapak, son ambalaj. Sıra readback'te yok |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | Güncel readback 18:36:20 **güncellemeden sonra** (güncelleme 18:21:56 commit ile 18:40:28 kaydı arasında; dosya mtime 18:36:20). `.bak` (18:21:55) ile fark yalnız `read_at`; state=draft, all_ok=true. Sınır: readback açıklama metnini içermiyor → canlı taslaktaki "Width: 14 mm" ve yeni 09 kartı readback ile doğrulanamadı (−3) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | A-030 — Samet elle yayınlar (D-021) |

**Sonuç:** READY_FOR_DRAFT → yayın onayı bekliyor (READY_FOR_APPROVAL, sınırda 90)
**Geri gönderilen departman ve düzeltmeler:** — (öneriler: 1) Samet'in 14 mm teyidi DECISIONS/OPEN_QUESTIONS'a tarihli işlensin; 14 mm taş başlığı ise ilanda "Top width: 14 mm" yazılsın. 2) Readback'e açıklama hash'i eklensin (IB-008). 3) Samet yayın öncesi taslakta açıklamada 14 mm'yi göz kontrolü yapsın.)
