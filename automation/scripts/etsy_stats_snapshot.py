"""Günlük ilan performans anlık görüntüsü (D-037, salt okuma, resmi API).
Kullanım: python etsy_stats_snapshot.py <tarih YYYY-MM-DD>
Yazar: operations/analytics/listings_<tarih>.json (ilan başına toplam görüntülenme, favori, başlık, tag, yayın tarihi)
       operations/analytics/reviews_<tarih>.json (mağaza yorumları)
Önceki günün dosyası varsa farkları (görüntülenme/favori artışı) ekrana basar.
Not: Etsy API ziyaret (visits), sipariş geliri, trafik kaynağı vermez; bunlar 'hesaplanamaz'."""
import json, os, sys, time, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_api

day = sys.argv[1]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "operations", "analytics")
os.makedirs(root, exist_ok=True)
s = etsy_api.session()

def get_all(path, params):
    out, offset = [], 0
    while True:
        r = s.get(f"{etsy_api.API}{path}", params={**params, "limit": 100, "offset": offset}, timeout=60)
        if r.status_code == 429:
            sys.exit("KIRMIZI: Etsy API 429 — dur, tekrar deneme yok.")
        r.raise_for_status()
        d = r.json(); out += d["results"]; offset += len(d["results"])
        if offset >= d["count"] or not d["results"]:
            return out
        time.sleep(1)

def save(name, data):
    p = os.path.join(root, name); tmp = p + ".tmp"
    json.dump(data, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(tmp, p)

L = get_all(f"/shops/{etsy_api.SHOP_ID}/listings", {"state": "active"})
rows = [{"id": str(x["listing_id"]), "title": x["title"], "views": x.get("views"), "favorites": x.get("num_favorers"),
         "tags": x.get("tags"), "section": x.get("shop_section_id"),
         "created": datetime.datetime.fromtimestamp(x["original_creation_timestamp"]).strftime("%Y-%m-%d")} for x in L]
save(f"listings_{day}.json", rows)
R = get_all(f"/shops/{etsy_api.SHOP_ID}/reviews", {})
save(f"reviews_{day}.json", [{"listing_id": x.get("listing_id"), "rating": x.get("rating"), "review": x.get("review"),
                              "created": x.get("create_timestamp")} for x in R])
print(f"{len(rows)} aktif ilan, {len(R)} yorum. Toplam görüntülenme {sum(r['views'] or 0 for r in rows)}, favori {sum(r['favorites'] or 0 for r in rows)}")
prev = sorted(f for f in os.listdir(root) if f.startswith("listings_") and f < f"listings_{day}.json")
if prev:
    P = {r["id"]: r for r in json.load(open(os.path.join(root, prev[-1]), encoding="utf-8"))}
    d = [(r["title"][:60], (r["views"] or 0) - (P.get(r["id"], {}).get("views") or 0),
          (r["favorites"] or 0) - (P.get(r["id"], {}).get("favorites") or 0)) for r in rows]
    print(f"Fark ({prev[-1][9:19]} → {day}): görüntülenme +{sum(x[1] for x in d)}, favori +{sum(x[2] for x in d)}")
    for t, v, f in sorted(d, key=lambda x: -x[1])[:5]:
        print(f"  +{v} görüntülenme, +{f} favori — {t}")
else:
    print("Önceki gün yok; farklar yarından itibaren hesaplanır.")
