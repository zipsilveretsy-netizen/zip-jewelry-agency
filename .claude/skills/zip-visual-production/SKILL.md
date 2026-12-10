---
name: zip-visual-production
description: Zip Jewelry ürünü için görsel üretim akışını yürütür — kaynak envanteri, konsept, boş sahne promptu, kompozit, bilgi kartı, QC, ZIP paketi. "Görselleri hazırla", "ürün envanterini çıkar", "konsepti hazırla", "hero oluştur", "tekrar", "altın versiyonunu hazırla", "görselleri kontrol et", "ZIP paketini hazırla" komutlarında kullan.
---
# Görsel üretim (ZIP-03)
0. Aktif standart **V4** (`brand/visual/VISUAL_STANDARD_V4.md`). Her slot için kaynak öncelik sırasını uygula: REAL_PHOTO › WEBSITE_IMAGE › REAL_PRODUCT_COMPOSITE › AI_MOCKUP. 03 slotu düzenlenmemiş Drive fotoğrafıdır, atlanamaz.
1. **Kaynak:** `cp -r templates/product-folder/VISUAL_PRODUCTION products/<slug>/` (yoksa). Ham dosyalar ürün kökündeki 01_/02_/03_'te; `VISUAL_PRODUCTION/00_ORIGINAL_SOURCES/SOURCES.md`'ye referans + sha256.
   - HEIC önizleme: `python3 automation/scripts/visual/heic_convert.py <HEIC> <klasör>`; fotoğrafları **gözle incele** (Read ile görüntüle).
2. **Envanter:** `templates/PRODUCT_SOURCE_INVENTORY.md` → semboller, yazılar (okunamıyorsa "okunamadı"), taşlar, foto kapsaması, çözünürlük (ürün bbox px; %70 kadraj için 1400 px/1,5× = en az ~935 px ürün genişliği gerekir).
3. **Konsept:** `VISUAL_CONCEPT.md` → koleksiyon (COLLECTION_SCENE_LIBRARY), sahne kiti, görsel planı, her görselin kaynağı, Etsy unedited foto seçimi, doldurulmuş boş sahne promptları (`05_EMPTY_AI_SCENES/PROMPTS.md`). → Samet onayı.
4. **HERO:** dekupe PNG (`04_TRANSPARENT_PNG`), sahne (`05_`), `composite.py` (`06_`) → `08_APPROVAL_PREVIEWS/SKU_01_HERO_V01.jpg` → onay.
5. Diğer görseller sırayla, her biri onaylı. Kartlar: `info_card.py`.
5b. Eksik açı: `AI_MOCKUP_PROMPTS.md` (en fazla 3; 01/03/05/kartlarda yasak) → referansla yan yana `contact_sheet.py` → V48–V52. Video: Drive videosu varsa `video_prepare.py`, yoksa `photo_motion_video.py` (3–15 sn).
6. `validate_images.py` → `contact_sheet.py` → `SKU_VISUAL_QC.md` (bağımsız kontrolcü) → `package_zip.py`.
7. `VISUAL_MANIFEST.json` her adımda güncel; registry history + TASK_QUEUE handoff.
