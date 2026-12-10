#!/usr/bin/env python3
"""Temas sayfası: contact_sheet.py <klasör> <çıktı.jpg> [sütun=4]. Dosya adları her karenin altına yazılır."""
import sys, pathlib
from PIL import Image, ImageDraw
d, out = pathlib.Path(sys.argv[1]), sys.argv[2]; cols = int(sys.argv[3]) if len(sys.argv) > 3 else 4
fs = sorted(d.glob("*.jpg")); T = 480; rows = (len(fs)+cols-1)//cols
sheet = Image.new("RGB", (cols*T, rows*(T+28)), "white"); dr = ImageDraw.Draw(sheet)
for i, f in enumerate(fs):
    im = Image.open(f).convert("RGB"); im.thumbnail((T, T))
    x, y = (i % cols)*T, (i//cols)*(T+28); sheet.paste(im, (x, y)); dr.text((x+4, y+T+6), f.name[:60], fill="black")
sheet.save(out, quality=88); print(out, len(fs), "görsel")
