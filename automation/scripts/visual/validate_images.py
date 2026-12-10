#!/usr/bin/env python3
"""Nihai Etsy görsellerini doğrular (V25–V28): kare 1:1, 2000×2000, JPG açılıyor, sRGB/ICC yok-veya-sRGB, ≤~1 MB uyarısı.
  validate_images.py <klasör veya dosyalar...>"""
import sys, pathlib, io
from PIL import Image, ImageCms
files = []
for a in sys.argv[1:]:
    p = pathlib.Path(a); files += sorted(p.glob("*.jpg")) if p.is_dir() else [p]
bad = 0
for f in files:
    errs, warns = [], []
    try:
        im = Image.open(f); im.verify(); im = Image.open(f)
    except Exception as e:
        print(f"FAIL {f.name}: açılamıyor ({e})"); bad += 1; continue
    if im.format != "JPEG": errs.append(f"format {im.format}")
    if im.size != (2000, 2000): errs.append(f"boyut {im.size}")
    if im.mode != "RGB": errs.append(f"mod {im.mode}")
    icc = im.info.get("icc_profile")
    if icc:
        desc = ImageCms.getProfileDescription(ImageCms.ImageCmsProfile(io.BytesIO(icc)))
        if "srgb" not in desc.lower(): errs.append(f"renk profili {desc.strip()}")
    size_mb = f.stat().st_size / 1e6
    if size_mb > 1.0: warns.append(f"{size_mb:.2f} MB (Etsy: >1 MB yükleme sorunu olabilir)")
    print(("FAIL " if errs else "PASS ") + f.name + (" — " + "; ".join(errs) if errs else "") + (" | UYARI: " + "; ".join(warns) if warns else ""))
    bad += bool(errs)
sys.exit(1 if bad else 0)
