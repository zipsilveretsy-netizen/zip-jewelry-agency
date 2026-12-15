# KONTROL.md — Viking Kurukafa Yüzüğü / Viking Skull Ring (viking-kurukafa-yuzugu)
Kontrol eden: ZIP-05 (ZIP-TASK-02, bağımsız alt-ajan) · Hazırlayan(lar): ZIP-00 (ek p5) + ZIP-06 (API taslak) · Tarih: 2026-12-15 20:33
Etsy: Draft [4640980752](https://www.etsy.com/your/shops/me/listing-editor/edit/4640980752) · Mod: D-028 (Etsy'ye/Chrome'a/internete girilmedi; yerel paket + `DRAFT_READBACK.json` 19:50:14)
Puan: **96/100** (görsel 28/30 · SEO 24/25 · teknik 14/15 · fiyat/varyant 20/20 · taslak/politika 10/10) · Sonuç: **GEÇTİ → READY_FOR_APPROVAL**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Sheet ürünü | GEÇTİ | `backups/sheet-snapshots/urunler_2026-12-15.xlsx` satır 132 (H=925 Ayar Gümüş) / 133 (H=Mikro Altın Kaplama); A = site URL; B = Viking Kurukafa Yüzüğü |
| K02 ⚑ | Sarı değil | GEÇTİ | Snapshot satır 132–133 dolgu 00000000; registry sheet_yellow=false |
| K03 ⚑ | Mükerrer yok | GEÇTİ | TASK-01 p5 API taraması (SKU eşleşmesi yok — rapora dayalı). Yerel analytics 2026-12-12: "Viking" geçen ilanlar Ragnarok Viking Ring (Helm of Awe mühür) ve Valkyrie Ring ×2 — farklı tasarım; kafatası+balta+düğüm bandı başka ilanda yok |
| K04 | Ürün adı | GEÇTİ | Viking Skull Ring |
| K05 | Web açıklaması | GEÇTİ | `00_SOURCE/website_original_tr.md`: "Ölümden korkmayan savaşçının mührü", kafatası = güç/bilgelik/ölümsüzlük — çeviri |
| K06 | Hikâye | GEÇTİ | Kaynakla aynı; ek iddia yok |
| K07 ⚑ | Ölçüler | GEÇTİ | Width 9.5 mm = Sheet E "9.5mm". Site "Yükseklik ~8 mm" diyor → ilanda Sheet kullanılmış (doğru) |
| K08 ⚑ | Birim | GEÇTİ | validator; kart 09 "9.5 mm / 13 g" |
| K09 ⚑ | Ağırlık | GEÇTİ | approx. 13 g = Sheet G "13 gram". Site ~10 gr (%30 fark) — Sheet esas; çelişki açık (teknik −1) |
| K10 | Drive klasörü | GEÇTİ | klasör 1pAt2VuP… = registry; IMG_3761–3764.HEIC + IMG_3765.MOV |
| K11 ⚑ | Gerçek foto doğru ürün | GEÇTİ | 03_real_unedited: ortada cilalı kafatası, iki yanda tarama çizgili balta başı, ip sarmalı saplar, daire içinde ok (Tiwaz) rünü, kenarlarda düğüm paneli — web 02 ile aynı |
| K12 ⚑ | Gerçek video | GEÇTİ | video_etsy.mp4 12,02 sn; 5. sn karesi: düğüm paneli + balta + kafatası görünüyor; readback videos=1 |
| K13 ⚑ | Görseller gerçeği temsil ediyor | GEÇTİ | 01 HERO ↔ 02 web ↔ 03 real: tek kafatası (ortada, dişli), iki simetrik balta başı (çapraz tarama + alt çizgiler), ip sarmalı saplar ve göz motifli sap uçları, daire içinde ↑ rünü (her iki yanda), Kelt düğüm panelleri, düz cilalı kenarlar — birebir. Fark: AI kafatası yüzeyi daha pürüzlü/dokulu (−1). Eklenmiş yazı/damga/taş yok; arka plandaki balta ve post ürün değil |
| K14 ⚑ | Sembol | GEÇTİ | Rün (↑ Tiwaz) sayısı/yönü ve düğüm deseni korunmuş; ekstra rün yok |
| K15 ⚑ | Etsy YZ kuralı | GEÇTİ | 03 + 13–15 gerçek (4 adet); mockup beyanı açıklamada. Not: 08_web (1600×1201) beyaz zeminde 3D CAD render — sitedeki haliyle, beyan kapsıyor (−1) |
| K16 | SEO başlığı | GEÇTİ | 87 karakter; Viking/Norse/Axe/Celtic Knot hepsi üründe görünür |
| K17 | ≤15 kelime | GEÇTİ | 15 kelime (sınırda) |
| K18 ⚑ | 13 etiket | GEÇTİ | 13; readback = listing.json birebir |
| K19 ⚑ | Etiket ≤20 | GEÇTİ | validator OK; en uzun "viking skull ring" 17 |
| K20 | Açıklama standardı | GEÇTİ | validator `--ring` OK. "rune-style symbols" ihtiyatlı ifade — iyi. Not: "Celtic knot" + "Viking" karışımı tarihsel olarak gevşek ama görsel olarak doğru (SEO −1) |
| K21 ⚑ | Materyal | GEÇTİ | 925 / Micro Gold Plated; altın yalnız "on request" |
| K22 | Attributes | GEÇTİ | Material multi [Sterling silver, Gold] + Gold solidity = Gold plated; Solid/14k yok |
| K23 | Bölüm | GEÇTİ | 61388194 = Mythology Rings (Valkyrie, Medusa, Dragon, Ragnarok aynı ID) |
| K24 ⚑ | 925 fiyatı | GEÇTİ | 21.789,45 TL = 212,58 × 2 × 51,25 (Sheet Y satır 132) |
| K25 ⚑ | Mikro altın fiyatı | GEÇTİ | 27.534,58 TL = 268,63 × 2 × 51,25 (Sheet Y satır 133); price_match GEÇTİ |
| K26 ⚑ | Para birimi | GEÇTİ | TL |
| K27 ⚑ | Varyant yapısı | GEÇTİ | 90 varyant, yalnız fiyat |
| K28 ⚑ | Kalıntı | GEÇTİ | Başka ürün adı yok; SKU Viking Kurukafa Yüzüğü-925/-gold |
| K29 | Görsel sırası | GEÇTİ | UPLOAD_ORDER 14 + ambalaj (son) = 15 = readback; 01 AI kapak, 03 gerçek |
| K30 ⚑ | Taslak kaydı + readback | GEÇTİ | state=draft, all_ok (19:50:14) |
| K31 ⚑ | Yayın onayı | ONAY BEKLİYOR | Samet elle yayınlar (D-021) |

**Ek not (Sheet):** Fiyat Barok ile aynı (satır 130–133, I–Y birebir). Kopya değil: E farklı (9.5mm ↔ 14mm); I = ağırlığa bağlı (13 g → 37 $, 4 üründe aynı). Ancak site ~10 g derken Sheet 13 g — ağırlık yanlışsa maliyet/fiyat da değişir; firma sahibine teyit önerilir.

**Sonuç:** READY_FOR_APPROVAL (kritik madde KALDI yok)
**İsteğe bağlı:** Site ~8 mm/~10 g ↔ Sheet 9,5 mm/13 g çelişkisi firma sahibine sorulsun (ZIP-01; fiyatı da etkiler).
