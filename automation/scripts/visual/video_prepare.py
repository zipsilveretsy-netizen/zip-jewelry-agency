#!/usr/bin/env python3
"""REAL_VIDEO hazırlığı: orijinal videoyu değiştirmeden Etsy kopyası üretir (kırpma süresi, ölçek, ses kaldırma).
Renk, şekil, efekt yok. Orijinal dosyaya dokunulmaz.
  video_prepare.py <girdi> <çıktı.mp4> [--start 0] [--dur 12] [--height 1080] [--crf 20]"""
import argparse, json, subprocess, sys, pathlib
ap = argparse.ArgumentParser(); ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--start", type=float, default=0); ap.add_argument("--dur", type=float, default=12)
ap.add_argument("--height", type=int, default=1080); ap.add_argument("--crf", type=int, default=20); a = ap.parse_args()
if not 3 <= a.dur <= 15: sys.exit("DUR: Etsy videosu 3–15 sn olmalı.")
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", a.src],
                                 capture_output=True, text=True, check=True).stdout)
if float(info["format"]["duration"]) < a.start + a.dur: sys.exit("DUR: video istenen aralıktan kısa.")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(a.start), "-t", str(a.dur), "-i", a.src,
                "-vf", f"scale=-2:'min({a.height},ih)'", "-an", "-c:v", "libx264", "-crf", str(a.crf),
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", a.out], check=True)
mb = pathlib.Path(a.out).stat().st_size / 1e6
print(f"OK {a.out} · {a.dur} sn · {mb:.1f} MB · sessiz · tür=REAL_VIDEO" + ("  ⚠️ >100 MB" if mb > 100 else ""))
