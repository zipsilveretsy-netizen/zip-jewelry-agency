"""Etsy aktif ilan anlık görüntüsünden Pinterest toplu pin CSV'si üretir.
Kullanım: python pinterest_csv.py SNAPSHOT.json OUT.csv START_UTC(YYYY-MM-DDTHH:MM) ARALIK_DK [--skip pinned_ids.txt]
Görsel pin: her ilan; video pin: anlık görüntüde video URL'si olan ilanlar."""
import csv, json, re, sys, datetime
snap, out, start, step = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
skip = set()
if "--skip" in sys.argv:
    skip = set(open(sys.argv[sys.argv.index("--skip") + 1], encoding="utf-8").read().split())
BOARDS = [
    ("Religious Jewelry", r"saint|chi rho|last supper|cross|thorns|eve and serpent|miraculous|creation of adam|christian|catholic"),
    ("Mythology Jewelry", r"valkyrie|dragon|\bflora\b|medusa|ragnarok|greek|athena|serpent|vestal|mytholog"),
    ("Historical & Gothic Rings", r"roman|gothic|knight|lion head|eagle|compass"),
    ("Animal & Symbolic Jewelry", r"."),
]
def board(t):
    t = t.lower()
    return next(b for b, rx in BOARDS if re.search(rx, t))
def short(t, n=100):
    t = t.replace("24K Gold Plated", "Gold Plated")
    if len(t) <= n: return t
    return t[:n].rsplit(",", 1)[0]
d = json.load(open(snap, encoding="utf-8"))
t0 = datetime.datetime.strptime(start, "%Y-%m-%dT%H:%M")
rows, i = [], 0
for kind in ("image", "video"):
    for x in d:
        if x["id"] in skip and kind == "image": continue
        if kind == "video" and not x.get("video"): continue
        if kind == "video" and (x["id"] + ":video") in skip: continue
        title = short(x["title"])
        if kind == "video":  # Pinterest aynı başlıklı satırları reddeder
            title = short(x["title"].split(",")[0] + " | Handcrafted in Our Istanbul Workshop (Video)")
        desc = (title + ". Handmade to order in our workshop in Balat, Istanbul. " +
                ("Micro gold plated over 925 sterling silver. " if "gold plated" in title.lower() else "925 sterling silver. ")
                + "Shop on Etsy: ZipJewelryDesign.")[:500]
        kw = ", ".join(p.strip() for p in title.split(",")[1:4])
        rows.append({"Title": title, "Media URL": x["video"] if kind == "video" else x["img"],
                     "Pinterest board": board(x["title"]), "Thumbnail": "", "Description": desc,
                     "Link": f"https://www.etsy.com/listing/{x['id']}",
                     "Publish date": (t0 + datetime.timedelta(minutes=step * i)).strftime("%Y-%m-%dT%H:%M:%S"),
                     "Keywords": kw, "_id": x["id"], "_kind": kind})
        i += 1
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=[k for k in rows[0] if not k.startswith("_")], extrasaction="ignore")
    w.writeheader(); w.writerows(rows)
json.dump([{"id": r["_id"], "kind": r["_kind"], "board": r["Pinterest board"], "at": r["Publish date"]} for r in rows],
          open(out.replace(".csv", "_manifest.json"), "w", encoding="utf-8"), indent=1)
from collections import Counter
print(len(rows), "pin;", Counter(r["Pinterest board"] for r in rows), "son:", rows[-1]["Publish date"])
