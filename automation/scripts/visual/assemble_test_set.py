#!/usr/bin/env python3
"""ZIP-03 — Deneme üretimi (2026-12-11) görsel seti: V4 sırasının kaynak-yetersiz ("lite") hali.
  assemble_test_set.py <slug> --hero <web dosyası> [--second <web dosyası>]
01 HERO = en iyi WEBSITE_IMAGE (V4 yedek kuralı; koleksiyon sahnesi kompoziti Samet onaylı boş sahne bekliyor)
02 STUDIO = ikinci WEBSITE_IMAGE · 03 REAL PHOTO UNEDITED = ilk Drive HEIC → JPG (yalnız format, 2000 px uzun kenar)
04–08 = kalan web görselleri (zincir tanıtım görseli hariç) · 13+ = kalan Drive fotoğrafları · 09/11/12/20 = bilgi kartları
Ürün piksellerine dokunulmaz: yalnız format dönüşümü ve en fazla 3000 px'e küçültme. Toplam ≤20.
"""
import argparse, json, pathlib, re
from PIL import Image, ImageOps
import pillow_heif
pillow_heif.register_heif_opener()
ROOT = pathlib.Path(__file__).resolve().parents[3]
ap = argparse.ArgumentParser(); ap.add_argument("slug"); ap.add_argument("--hero", required=True); ap.add_argument("--second")
a = ap.parse_args()
d = ROOT / "products" / a.slug; out = d / "07_FINAL_ETSY_IMAGES"; out.mkdir(exist_ok=True)
for old in out.glob("[0-9][0-9]_*.jpg"):
    if not re.match(r"\d\d_(details|ring_size|choose_chain|chain_length|order_care)\.jpg", old.name): old.unlink()

def save(src, name, max_side=3000):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    if max(im.size) > max_side: im.thumbnail((max_side, max_side), Image.LANCZOS)
    dst = out / name; im.save(dst, quality=93, subsampling=0); return dst.name, im.size

web = sorted(p for p in (d / "01_WEBSITE_IMAGES").iterdir() if p.suffix.lower() in (".webp", ".jpg", ".jpeg", ".png")
             and not p.name.startswith("paragraf-metniniz"))  # zincir tanıtım görseli = kart 11'de var
raw = sorted((d / "02_DRIVE_RAW_IMAGES").glob("*.HEIC")) + sorted((d / "02_DRIVE_RAW_IMAGES").glob("*.jpg"))
man = []
hero = d / "01_WEBSITE_IMAGES" / a.hero
man.append(("01", "HERO", "WEBSITE_IMAGE", *save(hero, "01_hero.jpg")))
rest = [w for w in web if w.name != a.hero]
second = next((w for w in rest if w.name == a.second), rest[0] if rest else None)
if second:
    man.append(("02", "STUDIO", "WEBSITE_IMAGE", *save(second, "02_studio.jpg"))); rest = [w for w in rest if w != second]
if not raw: raise SystemExit("DUR: Drive gerçek fotoğrafı yok — 03 zorunlu slot (Etsy kuralı)")
man.append(("03", "REAL_UNEDITED", "REAL_PHOTO", *save(raw[0], "03_real_unedited.jpg", 2000)))
slot = 4
for w in rest:
    if slot > 8: break
    man.append((f"{slot:02d}", "EXTRA_WEB", "WEBSITE_IMAGE", *save(w, f"{slot:02d}_web.jpg"))); slot += 1
for i, r in enumerate(raw[1:], 13):
    man.append((str(i), "EXTRA_REAL", "REAL_PHOTO", *save(r, f"{i}_real.jpg", 2000)))
files = sorted(p.name for p in out.glob("[0-9][0-9]_*.jpg"))
if len(files) > 20: raise SystemExit(f"DUR: {len(files)} görsel > 20")
(out / "UPLOAD_ORDER.json").write_text(json.dumps({"slug": a.slug, "order": files, "manifest": man,
    "note": "V4-lite deneme seti: 01 kompozit sahne yok (Samet onaylı boş sahne bekliyor), AI_MOCKUP yok."},
    ensure_ascii=False, indent=2), encoding="utf-8")
print(a.slug, len(files), files)
