#!/usr/bin/env python3
"""PHOTO_MOTION video: gerçek/web fotoğraflarından yavaş yakınlaşma + geçişli kısa video (V4, Etsy 3–15 sn).
Ürün pikselleri değişmez, yeni açı üretilmez; yalnız kadraj hareketi. Ses yok.
  photo_motion_video.py <çıktı.mp4> <foto1> [foto2 ...] [--sec 3.5] [--size 1080]
Çıktı türü manifestte PHOTO_MOTION olarak kaydedilir."""
import argparse, subprocess, sys, tempfile, pathlib
from PIL import Image, ImageOps
try:
    import pillow_heif; pillow_heif.register_heif_opener()
except ImportError:
    pass
ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("photos", nargs="+")
ap.add_argument("--sec", type=float, default=3.5); ap.add_argument("--size", type=int, default=1080)
a = ap.parse_args()
total = a.sec * len(a.photos)
if not 3 <= total <= 15:
    sys.exit(f"DUR: toplam süre {total:.1f} sn; Etsy 3–15 sn ister. --sec veya foto sayısını değiştir.")
S, fps = a.size, 30
tmp = pathlib.Path(tempfile.mkdtemp())
inputs, filters = [], []
for i, p in enumerate(a.photos):
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    w, h = im.size; s = min(w, h)
    im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((S * 2, S * 2), Image.LANCZOS)
    f = tmp / f"{i}.png"; im.save(f); inputs += ["-i", str(f)]
    n = int(a.sec * fps)
    filters.append(f"[{i}:v]zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={S}x{S}:fps={fps},format=yuv420p,setsar=1[v{i}]")
chain = "".join(f"[v{i}]" for i in range(len(a.photos))) + f"concat=n={len(a.photos)}:v=1:a=0[out]"
cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters + [chain]),
       "-map", "[out]", "-an", "-c:v", "libx264", "-crf", "20", "-movflags", "+faststart", a.out]
subprocess.run(cmd, check=True)
mb = pathlib.Path(a.out).stat().st_size / 1e6
print(f"OK {a.out} · {total:.1f} sn · {S}x{S} · {mb:.1f} MB · sessiz · tür=PHOTO_MOTION")
