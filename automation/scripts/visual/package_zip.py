#!/usr/bin/env python3
"""Etsy yükleme paketi: package_zip.py <09_FINAL_ETSY_IMAGES> <SKU> <çıktı_klasörü> [video.mp4]
Yalnız SKU_NN_*.jpg (onaylı nihai adlar) + isteğe bağlı SKU_PRODUCT_VIDEO.mp4 alınır; _V, _APPROVED, PNG, sahne vb. ALINMAZ.
Önce validate_images.py çalışır; FAIL varsa paket oluşturulmaz."""
import sys, pathlib, re, zipfile, subprocess
d, sku, outd = pathlib.Path(sys.argv[1]), sys.argv[2], pathlib.Path(sys.argv[3])
pat = re.compile(rf"^{re.escape(sku)}_\d{{2}}_[A-Z_]+\.jpg$")
imgs = sorted(f for f in d.iterdir() if pat.match(f.name))
skipped = sorted(f.name for f in d.iterdir() if f.is_file() and f not in imgs)
if not imgs: sys.exit("Nihai görsel bulunamadı")
r = subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("validate_images.py")), *map(str, imgs)])
if r.returncode: sys.exit("DUR: doğrulama başarısız, paket oluşturulmadı")
outd.mkdir(parents=True, exist_ok=True); z = outd / f"{sku}_ETSY_IMAGES_2000x2000.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for f in imgs: zf.write(f, f.name)
    if len(sys.argv) > 4: v = pathlib.Path(sys.argv[4]); zf.write(v, f"{sku}_PRODUCT_VIDEO.mp4")
print(z, len(imgs), "görsel"); print("Pakete alınmayanlar:", skipped)
