#!/usr/bin/env python3
"""HEIC → çalışma JPG'si (orijinal HEIC'e dokunmaz). EXIF yönü uygulanır, sRGB.
  heic_convert.py <girdi.HEIC> <çıktı_klasörü>   →  <ad>_work.jpg
Bu çıktı 'REAL_PHOTO' çalışma kopyasıdır; Etsy 'unedited' fotoğrafı olarak kullanılacaksa
yalnız kırpma/boyutlandırma/format değişikliği yapılabilir (ışık/renk YOK)."""
import sys, pathlib, pillow_heif
from PIL import Image, ImageOps
pillow_heif.register_heif_opener()
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
dst = out / (src.stem + "_work.jpg"); im.save(dst, quality=95, subsampling=0)
print(dst, im.size)
