#!/usr/bin/env python3
"""Bilgi kartı üretici (Pillow) — metin ASLA üretken YZ ile yazılmaz.
  info_card.py <product.json> <kart: details|production|care> <çıktı.jpg>
STİL TASLAKTIR (brand/visual/INFO_CARD_SPEC.md): marka font/renk onayı gelene kadar kalıcı standart değildir."""
import sys, json
from PIL import Image, ImageDraw, ImageFont
S = 2000; BG, FG, ACC = (21, 21, 21), (237, 230, 218), (184, 153, 90)
F = "/usr/share/fonts/truetype/dejavu/"
def font(n, s):
    try: return ImageFont.truetype(F + n, s)
    except OSError: return ImageFont.load_default()
H, B = font("DejaVuSerif.ttf", 104), font("DejaVuSans.ttf", 60)
p = json.load(open(sys.argv[1], encoding="utf-8")); kind, out = sys.argv[2], sys.argv[3]
m = p.get("measures", {})
def mv(k, label):
    v = m.get(k, {})
    return f"{label}: {v['value']:g} {v['unit']}" if v and v.get("value") is not None else None  # eksik ölçü gösterilmez
if kind == "details":
    title = "PRODUCT DETAILS"
    lines = ["Material: 925 Sterling Silver", "Available Finishes: Silver / Micro Gold Plated",
             mv("width", "Width"), mv("height", "Height"), mv("depth", "Depth"), mv("weight", "Weight"), "Made to Order"]
elif kind == "production":
    title = "PRODUCTION & SHIPPING"
    lines = ["Made to Order", "Production: 1–3 Business Days", "Express Shipping: Estimated 3–5 Business Days", "Made in Istanbul, Türkiye"]
elif kind == "care":
    title = "CARE & SUPPORT"
    lines = ["Avoid direct contact with perfumes and chemicals.", "Remove before swimming or showering.",
             "Clean gently with a soft cloth.", "Store in a dry place.", "Need assistance? Contact us through Etsy Messages."]
else: sys.exit("kart türü: details|production|care")
lines = [l for l in lines if l]
im = Image.new("RGB", (S, S), BG); d = ImageDraw.Draw(im)
tw = d.textlength(title, font=H); d.text(((S-tw)/2, 360), title, font=H, fill=FG)
d.line((S/2-220, 520, S/2+220, 520), fill=ACC, width=4)
y = 680
for l in lines:
    lw = d.textlength(l, font=B)
    if lw > S - 300: B2 = font("DejaVuSans.ttf", int(60 * (S-300) / lw)); lw = d.textlength(l, font=B2)
    else: B2 = B
    d.text(((S-lw)/2, y), l, font=B2, fill=FG); y += 120
d.text((S/2 - d.textlength("ZIP JEWELRY", font=font("DejaVuSerif.ttf", 44))/2, S-220), "ZIP JEWELRY", font=font("DejaVuSerif.ttf", 44), fill=ACC)
im.save(out, quality=90, optimize=True); print(out, "(TASLAK STİL)")
