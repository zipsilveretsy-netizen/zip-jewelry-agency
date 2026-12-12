"""Etsy aktif ilanlarını resmi API ile okuyup Pinterest anlık görüntüsü üretir (D-036).
Kullanım: python pinterest_snapshot.py OUT.json
Etsy sayfası açmaz; yalnız GET /shops/{shop}/listings?state=active (Images, Videos)."""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_api

out = sys.argv[1]
s = etsy_api.session()
items, offset = [], 0
while True:
    r = s.get(f"{etsy_api.API}/shops/{etsy_api.SHOP_ID}/listings",
              params={"state": "active", "limit": 100, "offset": offset, "includes": "Images,Videos"}, timeout=60)
    if r.status_code == 429:
        sys.exit("KIRMIZI: Etsy API 429 — dur, tekrar deneme yok.")
    r.raise_for_status()
    d = r.json()
    for x in d["results"]:
        imgs = sorted(x.get("images") or [], key=lambda i: i.get("rank", 99))
        vids = [v for v in (x.get("videos") or []) if v.get("video_state") == "active"]
        items.append({"id": str(x["listing_id"]), "title": x["title"],
                      "img": imgs[0]["url_fullxfull"] if imgs else "",
                      "video": vids[0]["video_url"] if vids else ""})
    offset += len(d["results"])
    if offset >= d["count"] or not d["results"]:
        break
    time.sleep(1)
items = [i for i in items if i["img"]]
tmp = out + ".tmp"
json.dump(items, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
os.replace(tmp, out)
print(len(items), "aktif ilan;", sum(1 for i in items if i["video"]), "videolu ->", out)
