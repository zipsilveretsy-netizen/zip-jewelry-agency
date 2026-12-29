#!/usr/bin/env python3
"""Bilgi kartı üretici (Pillow) — metin ASLA üretken YZ ile yazılmaz. 2000×2000 JPG, sRGB.
Marka stili (D-014): Samet'in onaylı kartlarından — brand/visual/INFO_CARD_SPEC.md, reference/*.png

  info_card.py <product.json> <kart> <çıktı.jpg> [--subtitle "ARCHANGEL MICHAEL PENDANT"]
  kart: details | story | ring_size | chain_length | bracelet_size | cuff_size | choose_chain | order_care | production | care
Veri: product.json (ölçüler, story_en) + brand/SIZE_GUIDES.json. Eksik ölçü gösterilmez."""
import argparse, json, math, pathlib, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageCms

ROOT = pathlib.Path(__file__).resolve().parents[3]
SIZES = json.load(open(ROOT / "brand/SIZE_GUIDES.json", encoding="utf-8"))
S = 2000
BG, CREAM, GOLD, GREY, LINE = (14, 13, 15), (238, 230, 222), (208, 180, 121), (170, 165, 160), (120, 104, 76)
_FONT_DIRS = [pathlib.Path("/usr/share/fonts/truetype/dejavu")]  # Linux/bulut
import importlib.util  # Windows / Mac: matplotlib paketi aynı DejaVu fontlarını taşır (D-015); import edilmez
_spec = importlib.util.find_spec("matplotlib")
if _spec and _spec.origin: _FONT_DIRS.append(pathlib.Path(_spec.origin).parent / "mpl-data/fonts/ttf")
F = next((str(d) + "/" for d in _FONT_DIRS if (d / "DejaVuSerif.ttf").exists()), None)
if F is None: raise SystemExit("DUR: DejaVu fontları yok (pip install matplotlib)")
def font(n, s): return ImageFont.truetype(F + n, s)
SERIF, SANS = "DejaVuSerif.ttf", "DejaVuSans.ttf"

ap = argparse.ArgumentParser(); ap.add_argument("product"); ap.add_argument("kind"); ap.add_argument("out")
ap.add_argument("--subtitle", default=None); a = ap.parse_args()
p = json.load(open(a.product, encoding="utf-8")); m = p.get("measures", {})
sub = a.subtitle or (p.get("name_en") or "").upper() or None

im = Image.new("RGB", (S, S), BG); d = ImageDraw.Draw(im)
def center(txt, y, f, fill):
    d.text(((S - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=fill)
def fit(txt, name, size, maxw):
    f = font(name, size)
    while d.textlength(txt, font=f) > maxw and size > 20: size -= 2; f = font(name, size)
    return f
def header(title, subtitle=None):
    d.rounded_rectangle((70, 70, S - 70, S - 70), radius=28, outline=LINE, width=3)
    center("ZIP JEWELRY", 170, font(SANS, 46), GOLD)
    center(title, 260, fit(title, SERIF, 120, S - 300), CREAM)
    y = 420
    if subtitle: center(subtitle, y, font(SANS, 40), GOLD); y += 80
    d.line((260, y, S - 260, y), fill=LINE, width=3); return y + 70
def footer(lines):
    y = S - 140 - 64 * len(lines)
    for txt, col, size in lines: center(txt, y, font(SANS, size), col); y += 64
def mv(k, label):
    v = m.get(k) or {}
    return (label, f"{v['value']:g} {v['unit']}") if v.get("value") is not None else None

k = a.kind
if k == "details":
    y = header("PRODUCT DETAILS", sub)
    rows = [("Material", "925 Sterling Silver"), ("Finishes", "Silver / Micro Gold Plated"),
            mv("width", "Width"), mv("height", "Height"), mv("depth", "Depth"), mv("weight", "Weight"),
            ("Made", "To order · Istanbul, Türkiye")]
    y += 60
    for r in filter(None, rows):
        d.text((420, y), r[0].upper(), font=font(SANS, 46), fill=GOLD)
        d.text((900, y - 6), r[1], font=font(SERIF, 64), fill=CREAM)
        y += 130; d.line((420, y - 34, S - 300, y - 34), fill=(40, 37, 40), width=2)
elif k == "story":
    story = p.get("story_en")
    if not story: raise SystemExit("DUR: product.json içinde story_en yok (ZIP-04 onaylı metni girilmeli).")
    y = header("THE STORY", sub) + 120
    for ln in textwrap.wrap(story, 42):
        center(ln, y, font(SERIF, 64), CREAM); y += 100
elif k == "ring_size":
    y = header("RING SIZE GUIDE", "TÜRKIYE (TR)  /  US (APPROX.)") + 10
    t = SIZES["ring_sizes"]["table"]; half = math.ceil(len(t) / 2); rh = 70
    for col, x0 in ((t[:half], 330), (t[half:], 1100)):
        d.text((x0 + 40, y), "TR", font=font(SANS, 52), fill=GOLD); d.text((x0 + 330, y), "US", font=font(SANS, 52), fill=GOLD)
        yy = y + 90
        for tr, us in col:
            d.text((x0 + 40, yy), tr, font=font(SANS, 46), fill=CREAM); d.text((x0 + 330, yy), us, font=font(SANS, 46), fill=CREAM)
            d.line((x0, yy + rh - 14, x0 + 580, yy + rh - 14), fill=(45, 42, 45), width=2); yy += rh
    footer([(SIZES["ring_sizes"]["note_en"], GREY, 36), ("Not sure of your size? Message us on Etsy.", GOLD, 44)])
elif k == "chain_length":
    y = header("CHAIN LENGTH GUIDE", "CHOOSE YOUR PERFECT FIT")
    cx, top = S / 2 - 200, y + 60
    d.arc((cx - 620, top + 40, cx + 620, top + 900), 205, 335, fill=GREY, width=4)  # omuz/boyun hattı
    for i, cm in enumerate(SIZES["chain_lengths_cm"]):
        depth = 330 + i * 95; w = 330 + i * 18
        d.arc((cx - w, top + depth - 2 * depth + 40, cx + w, top + depth + 40), 15, 165, fill=(150, 146, 140), width=3)
        py = top + depth + 40
        d.polygon([(cx, py - 26), (cx + 20, py - 6), (cx, py + 26), (cx - 20, py - 6)], outline=GOLD, fill=BG, width=3)
        d.line((cx + 30, py, cx + 640, py), fill=LINE, width=2)
        inch = SIZES["chain_lengths_in"][str(cm)]
        d.text((cx + 660, py - 34), f"{cm} cm", font=font(SERIF, 58), fill=CREAM)
        d.text((cx + 880, py - 20), f"{inch} in", font=font(SANS, 38), fill=GREY)
    yb = S - 470; d.line((260, yb, S - 260, yb), fill=LINE, width=3)
    center("AVAILABLE LENGTHS", yb + 40, font(SANS, 40), GOLD)
    center("  /  ".join(str(c) for c in SIZES["chain_lengths_cm"]) + " cm", yb + 110, font(SERIF, 72), CREAM)
    footer([(SIZES["chain_note_en"], GREY, 34)])
elif k == "bracelet_size":
    y = header("BRACELET SIZE GUIDE", "CHOOSE YOUR LENGTH") + 70
    d.text((560, y), "LENGTH", font=font(SANS, 48), fill=GOLD); d.text((1180, y), "INCHES", font=font(SANS, 48), fill=GOLD)
    yy = y + 100; step = 130 if len(SIZES["bracelet_lengths_cm"]) <= 6 else 110
    for cm in SIZES["bracelet_lengths_cm"]:
        d.text((560, yy), f"{cm} cm", font=font(SERIF, 64), fill=CREAM)
        d.text((1180, yy + 8), f"{SIZES['bracelet_lengths_in'][str(cm)]} in", font=font(SANS, 52), fill=GREY)
        d.line((520, yy + step - 25, S - 520, yy + step - 25), fill=(45, 42, 45), width=2); yy += step
    center(SIZES["bracelet_extra"]["text_en"], yy + 20, font(SERIF, 88), GOLD)
    center("AVAILABLE FOR EVERY LENGTH", yy + 130, font(SANS, 36), GREY)
    footer([("Not sure of your size? Message us on Etsy.", GOLD, 44)])
elif k == "cuff_size":  # D-057: açık uçlu kelepçe S/M/L
    y = header("CUFF SIZE GUIDE", "CHOOSE YOUR SIZE") + 90
    for x0, h in ((420, "SIZE"), (860, "LENGTH"), (1340, "INCHES")): d.text((x0, y), h, font=font(SANS, 48), fill=GOLD)
    yy = y + 120
    for sz, cm, inch in SIZES["cuff_sizes"]["table"]:
        d.text((440, yy), sz, font=font(SERIF, 72), fill=CREAM); d.text((860, yy), f"{cm} cm", font=font(SERIF, 64), fill=CREAM)
        d.text((1340, yy + 8), f"{inch} in", font=font(SANS, 52), fill=GREY)
        d.line((380, yy + 125, S - 380, yy + 125), fill=(45, 42, 45), width=2); yy += 160
    center("OPEN-ENDED CUFF", yy + 60, font(SANS, 40), GOLD)
    footer([("Measure your wrist and choose the closest size.", GREY, 36), ("Not sure of your size? Message us on Etsy.", GOLD, 44)])
elif k == "choose_chain":
    ct = SIZES["chain_types"]; src = Image.open(ROOT / ct["source_image"].split(" ")[0]).convert("RGB")
    y = header("CHOOSE YOUR CHAIN", sub) + 70
    for (name, desc), box in zip(ct["types"], ct["crops"]):
        strip = src.crop(tuple(box)); sc = 1400 / strip.width
        if sc > 1.5: raise SystemExit("DUR: zincir fotoğrafı 1,5×'ten fazla büyütme ister")
        strip = strip.resize((1400, round(strip.height * sc)), Image.LANCZOS)
        im.paste(strip, (300, y)); y += strip.height + 40
        center(name, y, font(SERIF, 64), CREAM); center(desc, y + 90, font(SANS, 38), GREY); y += 230
    yb = S - 430; d.line((260, yb, S - 260, yb), fill=LINE, width=3)
    center("AVAILABLE LENGTHS", yb + 40, font(SANS, 40), GOLD)
    center("  /  ".join(str(c) for c in SIZES["chain_lengths_cm"]) + " cm", yb + 110, font(SERIF, 64), CREAM)
    footer([("Select your preferred chain style and length at checkout.", GREY, 34)])
elif k in ("order_care", "production", "care"):
    title = {"order_care": "MADE TO ORDER · CARE", "production": "PRODUCTION & SHIPPING", "care": "CARE & SUPPORT"}[k]
    y = header(title, sub) + 60
    blocks = []
    if k in ("order_care", "production"):
        blocks.append(("PRODUCTION & SHIPPING", ["Handmade to order in Istanbul, Türkiye", "Production: 1–3 business days",
                                                  "Express shipping: estimated 3–5 business days"]))
    if k in ("order_care", "care"):
        blocks.append(("CARE", ["Avoid perfumes and chemicals", "Remove before swimming or showering",
                                 "Clean gently with a soft cloth · Store dry"]))
    for h, lines in blocks:
        center(h, y, font(SANS, 44), GOLD); y += 90
        for ln in lines: center(ln, y, font(SERIF, 58), CREAM); y += 92
        y += 70
    footer([("Delivery times are estimates.", GREY, 34), ("Questions? Message us on Etsy.", GOLD, 44)])
else:
    raise SystemExit("kart: details | story | ring_size | chain_length | bracelet_size | order_care | production | care")

im.save(a.out, quality=90, optimize=True, icc_profile=ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()); print(a.out, k)
