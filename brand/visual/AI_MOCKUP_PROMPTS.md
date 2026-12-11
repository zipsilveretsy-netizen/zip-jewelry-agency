# AI_MOCKUP_PROMPTS — Referans tabanlı mockup promptları (D-012)
Yalnız V4'te "Yedekte izinli" slotlar (04 ON HAND, 06 SIDE, 07 LIFESTYLE) için. Önce gerçek → web → kompozit denenir.
ChatGPT'ye en az 2 gerçek ürün fotoğrafı yüklenir. Prompt İngilizce. Ücretli API kullanılmaz.

## ORTAK SADAKAT BLOĞU (her promptun sonuna eklenir)
```
STRICT PRODUCT FIDELITY:
The jewelry in the attached reference photos is a real, existing product. Reproduce it EXACTLY as it is.
Do not redesign, simplify, stylize or "improve" it.
Keep identical: overall shape, band width and thickness, proportions, every relief figure, symbol, engraving and pattern, oxidized dark recesses, metal color and finish.
Do not add stones, text, hallmarks, 925 stamps, logos or new ornaments. Do not remove any detail.
If a surface of the product is not visible in the references, keep it out of view rather than inventing it.
Real product scale: [WIDTH_MM] mm wide face, [WEIGHT_G] g, sterling silver.
Photorealistic, natural light, no text, no watermark, square 1:1.
```

## 04 ON HAND
```
Professional jewelry photograph of the ring from the attached reference photos worn on the [index/middle/ring] finger of a [adult hand description], natural relaxed hand pose, neutral manicured nails, [collection-appropriate background, softly blurred]. The ring face is turned toward the camera at the same angle as reference photo 1.
+ STRICT PRODUCT FIDELITY
```

## 06 SIDE PROFILE
```
Clean studio side-profile photograph of the ring from the attached reference photos, standing upright on a [surface], camera at ring height, showing band thickness and the height of the top face. Only use details visible in the references; keep unseen areas in soft shadow.
+ STRICT PRODUCT FIDELITY
```

## 07 LIFESTYLE
```
Editorial lifestyle photograph for the [COLLECTION] collection: the ring from the attached reference photos resting on [scene materials from COLLECTION_SCENE_LIBRARY], [lighting direction matching reference]. The ring is the clear focal point, filling about 40–50% of the frame.
+ STRICT PRODUCT FIDELITY
```

## Kontrol (her çıktı)
Referans ve çıktıyı `contact_sheet.py` ile yan yana koy → VISUAL_QC V48–V53. Herhangi bir detay farkı = RED, sebebi manifest'e yaz, promptu düzelt, en fazla 3 deneme.

## 01 HERO (D-022) — onaylı örnek: Saint Mark (products/saintmark-aslani-yuzugu/VISUAL_PRODUCTION/05_EMPTY_AI_SCENES/PROMPTS.md)
```
Create an image. Premium Etsy hero product photograph of the EXACT [metal] [ring/pendant] shown in the attached reference photos ([which are renders / which is a real photo]).
Scene: [ring stands upright / pendant lies], front face toward the camera at a 3/4 angle like reference 1, resting on [collection surface: aged stone ledge / marble / dark oak]; softly blurred [collection background tied to the product story] at [golden hour / candlelight]; rich warm directional light from the upper left, deep controlled shadows, realistic contact shadow and subtle reflection.
Composition: tight, the product fills about 75% of the frame, face sharp with macro detail, shallow depth of field, product centered (Etsy crops thumbnails to portrait). Luxury editorial jewelry photography, photorealistic, square 1:1.
STRICT PRODUCT FIDELITY: ... Keep identical: [every figure, inscription text EXACTLY as written, frame, ornaments, oxidized recesses, band shape]. Do not add stones, text, hallmarks, logos, gold color or new ornaments. No hands, no people, no text overlay, no watermark.
```
İndirme: ChatGPT sayfasındaki 1254px görsel → JS fetch + a[download] → `VISUAL_PRODUCTION/10_AI_MOCKUPS/` → Lanczos 2000px JPG.
