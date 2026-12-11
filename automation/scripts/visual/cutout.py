#!/usr/bin/env python3
"""Ürün kesimi (Design Lock): gerçek/web ürün fotoğrafından şeffaf PNG.
Ürün piksellerine DOKUNMAZ; yalnız alfa kanalı (maske) üretir. OpenCV GrabCut.
  cutout.py --src IMG --out P.png --rect x0,y0,x1,y1 [--floor Y] [--feather 1.5] [--iters 8]
--floor: bu satırın altı (yansıma/zemin) tamamen saydam yapılır."""
import argparse, numpy as np, cv2
from PIL import Image, ImageFilter
ap = argparse.ArgumentParser()
ap.add_argument("--src", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--rect", required=True); ap.add_argument("--floor", type=int)
ap.add_argument("--erase", action="append", default=[], help="x0,y0,x1,y1 — zemin/yansıma kalıntısını saydam yap (tekrarlanabilir)")
ap.add_argument("--feather", type=float, default=1.5); ap.add_argument("--iters", type=int, default=8)
a = ap.parse_args()
im = Image.open(a.src).convert("RGB"); arr = np.array(im)
x0, y0, x1, y1 = map(int, a.rect.split(","))
if a.floor: y1 = min(y1, a.floor)
mask = np.zeros(arr.shape[:2], np.uint8)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(cv2.cvtColor(arr, cv2.COLOR_RGB2BGR), mask, (x0, y0, x1-x0, y1-y0), bgd, fgd, a.iters, cv2.GC_INIT_WITH_RECT)
m = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
if a.floor: m[a.floor:, :] = 0
for e in a.erase:
    ex0, ey0, ex1, ey1 = map(int, e.split(",")); m[ey0:ey1, ex0:ex1] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)           # en büyük parça = ürün
if n > 1:
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA])); m = np.where(lab == k, 255, 0).astype(np.uint8)
inv = cv2.bitwise_not(m); n2, lab2, st2, _ = cv2.connectedComponentsWithStats(inv, 8)
for j in range(1, n2):                                            # kenara değmeyen küçük delikleri doldur (gürültü)
    x, y, w, h, area = st2[j]
    if x > 0 and y > 0 and x + w < m.shape[1] and y + h < m.shape[0] and area < 0.002 * m.size: m[lab2 == j] = 255
alpha = Image.fromarray(m).filter(ImageFilter.GaussianBlur(a.feather)) if a.feather > 0 else Image.fromarray(m)
out = im.copy(); out.putalpha(alpha); out.save(a.out)
print(a.out, im.size, "ürün alanı %", round(100 * (m > 0).mean(), 1))
