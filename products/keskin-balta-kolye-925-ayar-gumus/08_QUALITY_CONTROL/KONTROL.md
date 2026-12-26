# KONTROL.md — Keskin Balta Kolye / Double Axe Necklace (keskin-balta-kolye-925-ayar-gumus)
Kontrol eden: ZIP-05 (ZIP-TASK-02, parti extra-2026-12-26-p7, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (paket), ZIP-06 (kopya taslak --into) · Tarih: 2026-12-26
Yöntem (D-028): Etsy/Chrome/API/Sheets/Drive'a girilmedi. Kaynak: yerel paket, `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:22:21+03:00), Sheet snapshot `urunler_2026-12-26.xlsx`, FX 51.604.
Listing ID: 4648975286 (draft) · Puan: Görsel 20/30 · SEO 22/25 · Teknik 14/15 · Fiyat/varyant 0/20 · Taslak/politika 4/10 = **60/100** · **FAIL (kritik: sadakat + fiyat)**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot satır 212 (H=925 Ayar Gümüş, C=Keskin Balta Kolye-925, Y=192.79), 213 (H=Mikro Altın Kaplama, C=Keskin Balta Kolye-gold, Y=229.06) |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | 212–213 dolgu yok/beyaz/FFEFEFEF; sarı değil |
| K03 ⚑ | Etsy mükerrer ürün kontrolü yapıldı (canlı + taslak) | GEÇTİ | Registry'de tek balta/axe kaydı (ZJ-103). Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı doğru | GEÇTİ | Keskin Balta → "Double Axe Necklace" (çift ağızlı balta gerçek fotoda doğrulandı) |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | website_original_tr.md ile uyumlu (karar sembolü, "Kararsızlık uzatır. Karar bitirir.") |
| K06 | Ürün hikâyesi doğru | GEÇTİ | Kaynak dışı tarihsel/köken iddiası yok. Kiril yazının anlamı verilmemiş (doğru tercih) |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=25mm, F=42mm ↔ açıklama ve 09_details 25 mm / 42 mm |
| K08 ⚑ | Ölçü birimleri doğru | GEÇTİ | mm; F sütunu başlığı cm ama değer "42mm" (data_issues kayıtlı) |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet G=9 gram ↔ "approx. 9 g" |
| K10 | Google Drive klasörü doğru | GEÇTİ | 1dCa46x…; IMG_4295–4298 + IMG_4299.MOV |
| K11 ⚑ | Gerçek ürün fotoğrafları doğru ürüne ait | GEÇTİ | 03_real_unedited: çift ay biçimli ağız, örgülü sap, tel sargı, halka + oluklu bağlantı, kenarda Kiril yazı "СЛАВА БОГАМ И / ПРЕДКАМ НАШИМ" |
| K12 ⚑ | Gerçek ürün videosu doğru ürüne ait | GEÇTİ | video_etsy.mp4 (9.3 sn) ← IMG_4299.MOV; readback videos=1 (kare içeriği QC'de açılmadı) |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | **KALDI** | 01_hero (BALTA_01_HERO_AI_v2): genel geometri, düğüm deseni, sap ve bağlantı uyumlu; ancak yazı değişmiş (K14) |
| K14 ⚑ | Gravür ve semboller korunmuş | **KALDI** | Gerçek ürün (03_real_unedited, 07_web, 04_web): sol ağız "СЛАВА БОГАМ **И**", sağ ağız "ПРЕДКАМ НАШИМ". Hero v2: sol ağızda yalnız "СЛАВА БОГАМ" — **"И" harfi/kelimesi silinmiş**. v1 Kiril yazı silindiği için reddedilmişti; v2 de yazıyı birebir korumuyor → Design Lock ihlali |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun | **KALDI** | Düzenlenmemiş gerçek foto var (03, 13–15) ve mockup beyanı var; fakat kapak gerçek ürünün gravürünü değiştiriyor (ETSY_POLICY / Design Lock) |
| K16 | SEO başlığı uygun | GEÇTİ | Ad başta; "Labrys" çift balta için betimleyici. Taş adı yok |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 97 karakter (sınırda) |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | Readback 13 = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | validator OK |
| K20 | Açıklama marka standardına uygun | GEÇTİ | Bölümler tam; D-050 iade metni; tahmini süre ifadesi |
| K21 ⚑ | Materyal bilgileri doğru | GEÇTİ | Micro gold plating over 925; solid gold yalnız on request |
| K22 | Etsy Attributes doğru | GEÇTİ | Material multi Sterling silver+Gold, Gold solidity=Gold plated, Spinner=No; şablon kalıntısı attribute görünmüyor |
| K23 | Mağaza bölümü doğru | GEÇTİ | 61559495 Symbolic Necklaces |
| K24 ⚑ | 925 Ayar Gümüş fiyatı doğru | **KALDI** | Beklenen 192.79×2×51.604 = **19.897,47 TL**; readback **19.147,00 TL** (≈ Y 185,52 $) — şablon kalıntısı, Tutsak ile birebir aynı |
| K25 ⚑ | Mikro Altın Kaplama fiyatı doğru | **KALDI** | Beklenen 229.06×2×51.604 = **23.640,82 TL**; readback **22.538,00 TL** (≈ Y 218,37 $) |
| K26 ⚑ | Para birimi doğru | GEÇTİ | TL mağaza (D-019); yöntem doğru, değer yanlış |
| K27 ⚑ | Varyant yapısı bozulmamış | GEÇTİ (kısmi) | variants=20 = 2×2×5 kolye standardı; readback materyal başına tek fiyat değeri. before/after kaydı yok |
| K28 ⚑ | Önceki üründen kalan içerik yok | **KALDI** | Fiyat şablondan; SKU readback'te yok → **DOĞRULANAMADI** (önceki kopyalarda SKU da kalmıştı). Başlık/etiket/görsel/video yenilenmiş |
| K29 | Görsel sıralaması doğru | GEÇTİ | 15 + ambalaj = readback images=16; 1. AI kapak, 3. düzenlenmemiş gerçek foto, son ambalaj (D-041) |
| K30 ⚑ | Taslak kaydedildi ve yeniden açılarak doğrulandı | **KALDI** | state=draft, all_ok=false (prices=false); price_manual=true sonrası yeni readback yok |
| K31 ⚑ | Yayın onayı alındı | UYGULANAMAZ | QC FAIL |

Ek bulgular (kritik değil): etiket "viking axe necklace" kaynakla desteklenmiyor — ürün üzerindeki yazı Kiril (Slav), Viking bağlantısı kaynakta yok; hero sahnesindeki Viking kalkanı da bu çağrışımı güçlendiriyor. "gift for him" / "mens necklace" site "erkek kolye kategorisi" ifadesiyle desteklenir.

**Sonuç:** REVISION_REQUIRED (QC: **FAIL — kritik sadakat (gravür) + fiyat/kopya kalıntısı**, 60/100)
**Geri gönderilen departman ve düzeltmeler:**
1. ZIP-03 (görsel): Kapak yeniden üretilsin; sol ağızda "СЛАВА БОГАМ И", sağda "ПРЕДКАМ НАШИМ" birebir olmalı (referans 07_web/04_web). Kabul olmazsa D-012 bariyeriyle gerçek/stüdyo görsel 1. sıraya.
2. ZIP-06 / Samet (panel): 20 varyantta 925 = **19.897,47 TL**, Micro Gold = **23.640,82 TL**; SKU `Keskin Balta Kolye-925` / `Keskin Balta Kolye-gold`.
3. Yeni DRAFT_READBACK (fiyat + SKU) alınsın; ardından QC tekrar.
4. (Öneri, ZIP-04) "viking axe necklace" etiketi kaynakla desteklenen bir terimle değiştirilsin (ör. "slavic axe pendant" yalnız Samet onayıyla; aksi halde "double axe necklace").
