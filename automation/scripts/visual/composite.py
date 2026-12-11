#!/usr/bin/env python3
"""Deterministik kompozit (Design Lock): gerçek ürün şeffaf PNG + YZ boş sahne → 2000×2000 JPG.
Ürün pikselleri yalnız ÖLÇEKLENİR (Lanczos) ve konumlanır; döndürme/perspektif/deformasyon YOK.
  composite.py --scene S.png --product P.png --out O.jpg [--fill 0.70] [--cx 0.5 --cy 0.52] [--shadow 0.35] [--max-upscale 1.5]
Büyütme 1,5×'i aşarsa DURUR (daha yüksek çözünürlüklü kaynak isteyin veya fill'i düşürün)."""
import argparse, sys
from PIL import Image, ImageFilter, ImageChops
ap = argparse.ArgumentParser()
ap.add_argument("--scene", required=True); ap.add_argument("--product", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--size", type=int, default=2000); ap.add_argument("--fill", type=float, default=0.70)
ap.add_argument("--cx", type=float, default=0.5); ap.add_argument("--cy", type=float, default=0.52)
ap.add_argument("--shadow", type=float, default=0.35); ap.add_argument("--max-upscale", type=float, default=1.5)
ap.add_argument("--reflect", type=float, default=0.0, help="cilalı zemin yansıması opaklığı (0=yok); ürünün dikey aynası, ürünün kendisi değişmez")
a = ap.parse_args()
S = a.size
scene = Image.open(a.scene).convert("RGB")
w, h = scene.size; side = min(w, h)
scene = scene.crop(((w-side)//2, (h-side)//2, (w-side)//2+side, (h-side)//2+side)).resize((S, S), Image.LANCZOS)
prod = Image.open(a.product).convert("RGBA")
bbox = prod.getchannel("A").getbbox()
if not bbox: sys.exit("PNG'de görünür ürün yok")
prod = prod.crop(bbox)
target = a.fill * S; scale = target / max(prod.size)
if scale > a.max_upscale:
    sys.exit(f"DUR: gereken büyütme {scale:.2f}× > {a.max_upscale}×. Kaynak ürün {prod.size}px. "
             f"En fazla fill={a.max_upscale*max(prod.size)/S:.2f} kullanılabilir veya yüksek çözünürlüklü foto isteyin.")
prod = prod.resize((round(prod.width*scale), round(prod.height*scale)), Image.LANCZOS)
x = round(a.cx*S - prod.width/2); y = round(a.cy*S - prod.height/2)
canvas = scene.convert("RGBA")
if a.shadow > 0:  # yumuşak temas gölgesi: ürün alfasından türetilmiş, aşağı kaydırılmış, bulanık
    alpha = prod.getchannel("A").point(lambda v: int(v * a.shadow))
    sh = Image.new("RGBA", prod.size, (0, 0, 0, 0)); sh.putalpha(alpha)
    sh = sh.resize((prod.width, max(1, int(prod.height*0.25))))
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0)); layer.paste(sh, (x, y + prod.height - sh.height//2), sh)
    canvas = Image.alpha_composite(canvas, layer.filter(ImageFilter.GaussianBlur(S*0.012)))
if a.reflect > 0:  # yansıma: ürünün ters kopyası, aşağı doğru sönen alfa + hafif bulanık (zemin katmanı, ürün pikselleri değişmez)
    from PIL import ImageOps
    r = ImageOps.flip(prod); h = r.height
    fade = Image.linear_gradient("L").resize((r.width, h)).point(lambda v: int((255 - v) * a.reflect))
    ra = ImageChops.multiply(r.getchannel("A"), fade); r.putalpha(ra)
    layer = Image.new("RGBA", (S, S), (0, 0, 0, 0)); layer.paste(r, (x, y + prod.height - 2), r)
    canvas = Image.alpha_composite(canvas, layer.filter(ImageFilter.GaussianBlur(S*0.004)))
canvas.alpha_composite(prod, (x, y))
canvas.convert("RGB").save(a.out, quality=90, subsampling=0, optimize=True)
print(f"OK {a.out} ölçek={scale:.3f}× konum=({x},{y}) ürün={prod.size}")
