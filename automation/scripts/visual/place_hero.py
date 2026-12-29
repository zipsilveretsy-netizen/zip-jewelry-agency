#!/usr/bin/env python3
"""ZIP-03 — Kabul edilen ChatGPT kapağını 01'e yerleştirir (D-040) ve UPLOAD_ORDER.json'u yeniden kurar.
  place_hero.py <slug> <ai_png>
Mevcut 01_hero.jpg (web görseli) ilk boş 04–08 slotuna taşınır. AI kapak: merkez kare, Lanczos 2000 px.
Sıra: 07_FINAL_ETSY_IMAGES içindeki tüm NN_*.jpg (ada göre); ambalaj son görseli etsy_draft.py ekler (D-041)."""
import json, pathlib, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[3]
slug, ai = sys.argv[1], pathlib.Path(sys.argv[2])
out = ROOT / "products" / slug / "07_FINAL_ETSY_IMAGES"
up = json.loads((out / "UPLOAD_ORDER.json").read_text(encoding="utf-8"))
man = up.get("manifest", [])
if not any(m[2] == "AI_MOCKUP" for m in man if m[0] == "01"):
    for n in range(4, 9):
        dst = out / f"{n:02d}_web.jpg"
        if not dst.exists():
            (out / "01_hero.jpg").replace(dst)
            for m in man:
                if m[0] == "01": m[0], m[1], m[3] = f"{n:02d}", "EXTRA_WEB", dst.name
            break
im = Image.open(ai).convert("RGB"); w, h = im.size; s = min(w, h)
im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((2000, 2000), Image.LANCZOS)
im.save(out / "01_hero.jpg", quality=93, subsampling=0)
man = [m for m in man if m[0] != "01"] + [["01", "HERO", "AI_MOCKUP", "01_hero.jpg", [2000, 2000], ai.name]]
files = sorted(p.name for p in out.glob("[0-9][0-9]_*.jpg"))
if len(files) > 19: sys.exit(f"DUR: {len(files)} ürün görseli > 19 (D-041 ambalaj için yer)")
up.update(order=files, manifest=sorted(man, key=lambda m: m[0]), note="01 HERO = ChatGPT AI_MOCKUP (D-040); kartlar info_card.py; ambalaj sonda (etsy_draft.py, D-041)")
t = out / "UPLOAD_ORDER.tmp"; t.write_text(json.dumps(up, ensure_ascii=False, indent=2), encoding="utf-8"); t.replace(out / "UPLOAD_ORDER.json")
print(slug, len(files), files)
