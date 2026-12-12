# VISUAL_STANDARD_V4 — Zip Jewelry AKTİF görsel standardı
Durum: **AKTİF** (D-009, 2026-12-10). V3 (11) ve V2 (12) referans olarak korunur, üretimde kullanılmaz.
Tasarlayan: Claude (ZIP-03), Samet'in yetkisiyle ("sen daha iyisini yapabilirsin").
Temel: V3'ün gerçek piksel koruması + V2'nin gerçek foto slotu + Samet'in kaynak kararları (D-011, D-012) + Etsy resmî kuralı (ETSY_POLICY.md).

## Neden V4
1. **Hat hiç tıkanmaz:** her slotun yedek kaynağı var (gerçek → web → kompozit → YZ mockup). Eksik foto = bekleme değil, bir alt kaynağa geçiş.
2. **Etsy kuralı garanti:** 03 numara her ilanda düzenlenmemiş gerçek foto (kırpma/boyut dışında dokunulmaz).
3. **Sadakat korunur:** YZ'nin ürünü çizdiği görseller (AI_MOCKUP) sınırlı (en fazla 3), etiketli ve referansla yan yana kontrol edilir. Makro ve yazılı kartlar asla YZ ile üretilmez.
4. **Daha az, daha güçlü kart:** V3'ün 10+11 kartı tek karta birleşti; boşalan yer gerçek fotoğraflara ayrıldı (Etsy'de 20'ye kadar foto — ilk taslakta doğrulanacak).

## Kaynak öncelik sırası (her slot için)
`REAL_PHOTO` (Drive ham) › `WEBSITE_IMAGE` (zipjewelrydesign.com) › `REAL_PRODUCT_COMPOSITE` (gerçek piksel + YZ boş sahne) › `AI_MOCKUP` (referanstan YZ üretimi, D-012) › `INFORMATION_CARD` (deterministik)

## Set (1:1 · 2000×2000 · JPG · sRGB · ≤1 MB hedef)
| # | Slot | Dosya | Birincil kaynak | Yedek | YZ izni |
|---|---|---|---|---|---|
| 01 | HERO | SKU_01_HERO.jpg | AI_MOCKUP tematik sahne, gerçek ürün referanslı (D-022) | En iyi gerçek/web foto (kare, ürün büyük) | İzinli — sadakat kontrolü zorunlu |
| 02 | STUDIO | SKU_02_STUDIO.jpg | WEBSITE_IMAGE (en net ürün fotoğrafı) | REAL_PHOTO kırpma | Yok |
| 03 | REAL PHOTO — UNEDITED | SKU_03_REAL_UNEDITED.jpg | Drive ham foto; **yalnız kırpma/boyut/format** | Başka ham foto | **YASAK** — zorunlu slot |
| 04 | ON HAND | SKU_04_ON_HAND.jpg | Gerçek elde çekim | AI_MOCKUP (el + gerçek ürün referansı) | Yedekte izinli |
| 05 | MACRO DETAIL | SKU_05_MACRO.jpg | REAL/WEBSITE yüksek çözünürlük kırpma | — (kaynak yetmezse slot atlanır) | **YASAK** |
| 06 | SIDE PROFILE | SKU_06_SIDE.jpg | Gerçek/web yan açı | AI_MOCKUP | Yedekte izinli |
| 07 | LIFESTYLE | SKU_07_LIFESTYLE.jpg | REAL_PRODUCT_COMPOSITE | AI_MOCKUP | Yedekte izinli |
| 08 | FINISH OPTIONS | SKU_08_FINISH.jpg | Gümüş + altın gerçek foto | FINISH_SIMULATION (deterministik renk, "preview" etiketi) | Yalnız renk, şekil değil |
| 09 | PRODUCT DETAILS | SKU_09_DETAILS.jpg | INFORMATION_CARD (Sheet ölçüleri) | — | Yazı YZ'ye yazdırılmaz |
| 10 | THE STORY | SKU_10_STORY.jpg | INFORMATION_CARD (web açıklaması) | — | Yazı YZ'ye yazdırılmaz |
| 11 | SIZE GUIDE | SKU_11_SIZE_GUIDE.jpg | Yüzük: `info_card.py ring_size` · Kolye: `chain_length` + CHOOSE YOUR CHAIN (tüm kolyeler, D-015) · Bileklik: `bracelet_size` — veri `brand/SIZE_GUIDES.json` (D-014) | — | Yok |
| 12 | MADE TO ORDER · CARE | SKU_12_ORDER_CARE.jpg | INFORMATION_CARD (üretim + kargo tahmini + bakım) | — | Yok |
| 13–19 | EK GERÇEK FOTOLAR | SKU_13_RAW.jpg … | Kalan Drive ham fotolar / web görselleri (D-011) | — | Yok |
| **SON** | PACKAGING (D-041) | `brand/reference/PACKAGING_LAST_IMAGE.jpg` | Gerçek ambalaj fotoğrafı (Zip Jewelry çanta, kutular, kart); düzenlenmez | — | **YASAK** — her ilanda zorunlu, hep en sonda |

Sıra kuralı: 01–03 değişmez (arama küçük resmi + güven + Etsy kuralı). Ambalaj görseli her zaman son sırada (D-041); bu yüzden ürün görselleri en fazla 19. `etsy_draft.py` bunu otomatik ekler, UPLOAD_ORDER'a yazılmaz. Eksik slot atlanır, numaralar kaymaz (dosya adı sabit, Etsy sırası boşluksuz).

## Video (Etsy: 3–15 sn, ≤100 MB, ses kaldırılır)
1. **REAL_VIDEO:** Drive videosu → `video_prepare.py` ile kırpma/ölçek (renk ve şekle dokunmadan).
2. **PHOTO_MOTION:** Video yoksa gerçek/web fotoğraflarından yavaş yakınlaşma + geçiş (`photo_motion_video.py`). Ürün pikselleri değişmez, yeni açı üretilmez.
3. **AI_VIDEO:** Yalnız ürün bazında Samet onayıyla (APPROVAL_QUEUE). Etiketlenir.

## AI_MOCKUP kuralları (D-012 güvenlik bariyeri)
- Prompt: `brand/visual/AI_MOCKUP_PROMPTS.md`. Girdi: en az 2 açıdan gerçek ürün referansı. ChatGPT web (Samet hesabı), ücretli API yok.
- Bir ilanda en fazla **3** AI_MOCKUP. 03, 05 ve bilgi kartlarında asla. 01'de izinli (D-022, 2026-12-11).
- Her mockup referansla yan yana kontrol edilir (V48–V53). Figür, sembol, gravür, taş, oran farklıysa → **RED**. 3 denemede tutmazsa slot kompozite veya atlamaya düşer.
- Ölçek Sheet genişliğine uymalı (ör. 12 mm bant yetişkin parmakta abartılı görünmemeli).
- Manifestte `AI_MOCKUP`, `ai_used: true`, referans dosyaları ve deneme sayısı kaydedilir.
- İlan açıklamasına beyan satırı (ETSY_POLICY.md önerisi) eklenir.

## Altın kaplama
Gerçek altın kaplama fotoğrafı varsa o kullanılır. Yoksa FINISH_SIMULATION: aynı gerçek fotoğrafta yalnız metal yüzeylerin renk tonu değiştirilir; oksit/gravür/şekil korunur; kartta "Gold finish preview" yazar.

## Onay
İlk ürünlerde her görsel ayrı onay (VISUAL_APPROVAL_WORKFLOW). Samet toplu onaya geçerse karar olarak kaydedilir.
