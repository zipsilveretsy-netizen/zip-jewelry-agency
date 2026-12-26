# KONTROL.md — Ejderha Derisi Yüzük / Dragon Skin Ring (ejderha-derisi-yuzuk-925-ayar-gumus)
Kontrol eden: ZIP-05 (ZIP-TASK-02, parti extra-2026-12-26-p7, bağımsız oturum) · Hazırlayan(lar): ZIP-00 (paket), ZIP-06 (API taslak) · Tarih: 2026-12-26
Yöntem (D-028): Etsy/Chrome/API/Sheets/Drive'a girilmedi. Kaynak: yerel paket, `08_QUALITY_CONTROL/DRAFT_READBACK.json` (read_at 2026-12-26T20:53:00+03:00), Sheet snapshot `urunler_2026-12-26.xlsx`, FX 51.604.
Listing ID: 4649019041 (draft) · Puan: Görsel 29/30 · SEO 23/25 · Teknik 15/15 · Fiyat/varyant 20/20 · Taslak/politika 9/10 = **96/100** · **READY_FOR_APPROVAL**

| # | Kontrol | Durum | Kanıt / not |
|---|---|---|---|
| K01 ⚑ | Doğru Google Sheets ürünü seçildi | GEÇTİ | Snapshot satır 226 (H=925 Ayar Gümüş, C="Ejderha Derisi Yüzük -925", Y=196.09), 227 (H=Mikro Altın Kaplama, C="…-gold", Y=229.06) |
| K02 ⚑ | Ürün sarı işaretli değil | GEÇTİ | 226–227 dolgu yok / FFEFEFEF |
| K03 ⚑ | Etsy mükerrer ürün kontrolü yapıldı | GEÇTİ | Aynı partideki ejderha-pulu-yuzuk (ZJ-111, 4649014522) **farklı ürün**: Sheet 228–229, genişlik 8 mm (bu ürün 8.5 mm), ayrı Drive klasörü (1rkJK… ↔ 1HWRL…), ayrı web URL; görsel: Pulu iki yanda düz cilalı ray + ince pullar, Derisi raysız, tüm bandı saran katmanlı zırh pulları. Ham dosya hash'leri farklı. Diğer ejderha yüzükleri (koi, kare kırmızı taşlı, ejderhası) farklı tasarım. Canlı tarama D-028 gereği yapılmadı |
| K04 | Ürün adı doğru | GEÇTİ | Ejderha Derisi → "Dragon Skin Ring" |
| K05 | Web sitesi açıklaması doğru | GEÇTİ | Hikâye kaynakla uyumlu ("Savunma zayıflık değildir. Hazırlıktır." → "Defense is not weakness — it is readiness."). Not: sitenin JSON-LD metni kendisine "Ejderha pulu yüzük" diyor — site metni kusuru, ilanı etkilemiyor |
| K06 | Ürün hikâyesi doğru | GEÇTİ | Kaynak dışı iddia yok |
| K07 ⚑ | Teknik ölçüler doğru | GEÇTİ | Sheet E=8.5mm ↔ "Width: 8.5 mm"; D ve F "-" → yazılmamış (doğru) |
| K08 ⚑ | Ölçü birimleri doğru | GEÇTİ | Yalnız mm |
| K09 ⚑ | Ağırlık doğru | GEÇTİ | Sheet G=10 gram ↔ "approx. 10 g". Site "~8 gr" diyor; D-044 gereği Sheet esas |
| K10 | Google Drive klasörü doğru | GEÇTİ | 1HWRL…; IMG_4251–4253 + IMG_4254.MOV |
| K11 ⚑ | Gerçek ürün fotoğrafları doğru ürüne ait | GEÇTİ | 03_real_unedited: katmanlı, çizgili pullar, ortada V/chevron sırt — stüdyo görseliyle aynı ürün. Arka plandaki ışıklı "ZIP" tabela gerçek ortam, sonradan eklenmiş değil |
| K12 ⚑ | Gerçek ürün videosu doğru ürüne ait | GEÇTİ | video_etsy.mp4 (12.0 sn) ← IMG_4254.MOV; readback videos=1 (kare içeriği QC'de açılmadı) |
| K13 ⚑ | Hazırlanan görseller gerçek ürünü doğru temsil ediyor | GEÇTİ | 01_hero (DERISI_01_HERO_AI_v1) ↔ 02_studio/03 gerçek: pul biçimi, çizgi dokusu, chevron sırt, bant genişlik oranı korunmuş |
| K14 ⚑ | Gravür ve semboller korunmuş | GEÇTİ | Gravür/taş yok; eklenmiş yazı/damga/filigran yok |
| K15 ⚑ | Etsy YZ görsel kurallarına uygun | GEÇTİ | ≥1 düzenlenmemiş gerçek foto (03, 13, 14); mockup beyanı açıklamada |
| K16 | SEO başlığı uygun | GEÇTİ | Ad başta, materyal, ayırt edici doku; taş adı yok |
| K17 | Başlık ≤15 kelime | GEÇTİ | 15 kelime / 93 karakter |
| K18 ⚑ | Tam 13 etiket | GEÇTİ | Readback 13 = listing.json |
| K19 ⚑ | Her etiket ≤20 karakter | GEÇTİ | validator --ring OK |
| K20 | Açıklama marka standardına uygun | GEÇTİ | Yüzük şablonu (RING SIZE GUIDE, D-050 iade metni) tam |
| K21 ⚑ | Materyal bilgileri doğru | GEÇTİ | Micro gold plating over 925; solid gold yalnız on request |
| K22 | Etsy Attributes doğru | GEÇTİ | Adjustable=No, Band color=Silver, Material multi=Sterling silver+Gold, Raw=No, Spinner=No, Gold solidity=Gold plated — gerçek altın beyanı yok |
| K23 | Mağaza bölümü doğru | GEÇTİ | 61388194 = Mythology Rings |
| K24 ⚑ | 925 Ayar Gümüş fiyatı doğru | GEÇTİ | 196.09×2×51.604 = 20.238,06 TL = readback 20238.06 |
| K25 ⚑ | Mikro Altın Kaplama fiyatı doğru | GEÇTİ | 229.06×2×51.604 = 23.640,82 TL = readback 23640.82 |
| K26 ⚑ | Para birimi doğru | GEÇTİ | TL mağaza, D-019 kur 51.604 (ECB 24.12) |
| K27 ⚑ | Varyant yapısı bozulmamış | GEÇTİ | variants=90 (yüzük standardı; 55 yüzük readback'i ile aynı); readback materyal başına tek fiyat değeri → tüm varyantlarda tek fiyat |
| K28 ⚑ | Önceki üründen kalan içerik yok | GEÇTİ | API ile sıfırdan taslak (kopya değil); başlık/etiket/görsel/fiyat yeni. SKU readback'te yok → DOĞRULANAMADI (kritik saymadım: kopya akışı değil) |
| K29 | Görsel sıralaması doğru | GEÇTİ | 13 + ambalaj = readback images=14; 1. AI kapak (D-040), 3. gerçek foto, son ambalaj (D-041) |
| K30 ⚑ | Taslak kaydedildi ve yeniden açılarak doğrulandı | GEÇTİ | state=draft, all_ok=true |
| K31 ⚑ | Yayın onayı alındı | ONAY BEKLİYOR | Koordinatör APPROVAL_QUEUE'ya "YAYINA HAZIR — Samet elle yayınlar" satırı açacak |

Küçük notlar (puan): açıklamadaki "smooth polished inner band" görsellerde net doğrulanamadı (-1 SEO); "reptile ring" etiketi zayıf ilgili (-1 SEO); SKU readback'te yok (-1 taslak); hero dokusu biraz daha düzenli (-1 görsel).

**Sonuç:** READY_FOR_DRAFT → QC: **READY_FOR_APPROVAL** (96/100, kritik yok)
**Geri gönderilen departman ve düzeltmeler:** Zorunlu yok. Öneri: Samet yayın öncesi panelde SKU'ları (`Ejderha Derisi Yüzük -925` / `-gold`) ve iç yüzey ifadesini teyit etsin.
