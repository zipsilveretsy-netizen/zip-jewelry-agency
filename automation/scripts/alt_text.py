"""Etsy ilan görsellerine alt text yazar (resmi API; mevcut görsel listing_image_id + rank ile yeniden atanır,
yeni yükleme / overwrite / silme YOK). Samet 2026-12-27: "alt text yoksa ekle her gün 20 ürün" (D-056).

Kullanım (automation/scripts içinden):
  python alt_text.py queue               -> operations/alt_text/QUEUE.json (alt text'i eksik aktif ilanlar, çok görüntülenen önce)
  python alt_text.py next [N]            -> sıradaki N ilan
  python alt_text.py sheet <id>          -> operations/alt_text/work/<id>.jpg (numaralı kontakt sayfası) + <id>.todo.json
  python alt_text.py apply <id> [--dry]  -> work/<id>.json {"<rank>": "alt text", ...} yazar, geri okur, STATUS.json

Kurallar: alt text görselde GÖRÜNENİ anlatır (uydurma yok), ≤250 karakter (Etsy sınırı 500), İngilizce.
Mikro altın kaplama asla "solid gold" / "gold ring" diye yazılmaz → "gold plated". Mockup kapak da ürünü anlatır.
Bilgi kartında yazanı özetler (ör. "size guide card"). Görseller arası rastgele 8–15 sn bekleme.
"""
import html, io, json, os, random, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_api as E  # noqa: E402

SHOP = 69025182
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIR = os.path.join(ROOT, "operations", "alt_text")
WORK = os.path.join(DIR, "work")
QUEUE = os.path.join(DIR, "QUEUE.json")
STATUS = os.path.join(DIR, "STATUS.json")
BANNED = ["solid gold", "real gold", "pure gold", "14k", "18k", "24k gold ring"]


def jload(p, d):
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else d


def jsave(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.isfile(p):
        shutil.copy2(p, p + ".bak")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def get(s, path, **kw):
    r = s.get(E.API + path, timeout=60, **kw)
    if r.status_code == 429:
        sys.exit("KIRMIZI: 429 — dur, Samet'e bildir.")
    r.raise_for_status()
    return r.json()


def cmd_queue():
    s = E.session()
    out, off = [], 0
    while True:
        r = get(s, f"/shops/{SHOP}/listings", params={"state": "active", "limit": 100, "offset": off, "includes": "Images"})
        out += r["results"]; off += 100
        if off >= r["count"]:
            break
        time.sleep(1)
    st = jload(STATUS, {"done": {}, "skip": {}})
    q = []
    for x in out:
        miss = sum(1 for i in (x.get("images") or []) if not (i.get("alt_text") or "").strip())
        if miss:
            q.append({"listing_id": x["listing_id"], "title": x["title"][:80], "views": x.get("views") or 0,
                      "favs": x.get("num_favorers") or 0, "missing": miss})
    q.sort(key=lambda i: -(i["views"] + 20 * i["favs"]))
    jsave(QUEUE, {"built_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "items": q})
    print("aktif:", len(out), "| alt text eksik ilan:", len(q), "| eksik görsel:", sum(i["missing"] for i in q))


def cmd_next(n):
    st = jload(STATUS, {"done": {}, "skip": {}})
    for i in [i for i in jload(QUEUE, {"items": []})["items"] if str(i["listing_id"]) not in st["done"]][:n]:
        print(i["listing_id"], i["missing"], i["title"])


def cmd_sheet(lid):
    import requests
    from PIL import Image, ImageDraw
    s = E.session()
    L = get(s, f"/listings/{lid}")
    ims = sorted(get(s, f"/listings/{lid}/images")["results"], key=lambda i: i["rank"])
    th = []
    for i in ims:
        b = requests.get(i["url_570xN"], timeout=60).content
        im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((380, 380))
        c = Image.new("RGB", (380, 405), "white"); c.paste(im, ((380 - im.width) // 2, 0))
        ImageDraw.Draw(c).text((6, 386), f"#{i['rank']}  id {i['listing_image_id']}", fill="black"); th.append(c)
    cols = 4
    W = Image.new("RGB", (380 * cols, 405 * ((len(th) + cols - 1) // cols)), "white")
    for k, t in enumerate(th):
        W.paste(t, ((k % cols) * 380, (k // cols) * 405))
    os.makedirs(WORK, exist_ok=True)
    W.save(os.path.join(WORK, f"{lid}.jpg"), quality=82)
    todo = {"listing_id": lid, "title": L["title"], "description_head": L["description"][:900],
            "images": [{"rank": i["rank"], "listing_image_id": i["listing_image_id"], "alt_text": i.get("alt_text") or ""} for i in ims]}
    jsave(os.path.join(WORK, f"{lid}.todo.json"), todo)
    print(os.path.join(WORK, f"{lid}.jpg"), "|", len(ims), "görsel |", L["title"][:90])


def cmd_apply(lid, dry):
    s = E.session()
    alts = jload(os.path.join(WORK, f"{lid}.json"), None)
    if not alts:
        sys.exit(f"work/{lid}.json yok")
    ims = sorted(get(s, f"/listings/{lid}/images")["results"], key=lambda i: i["rank"])
    order = [i["listing_image_id"] for i in ims]
    errs = []
    for i in ims:
        t = (alts.get(str(i["rank"])) or "").strip()
        if not t:
            errs.append(f"#{i['rank']} metin yok"); continue
        if len(t) > 250 or any(b in t.lower() for b in BANNED) or "gold ring" in t.lower() and "plated" not in t.lower():
            errs.append(f"#{i['rank']} kural dışı: {t[:60]}")
    if errs:
        sys.exit("Yazılmadı: " + "; ".join(errs))
    if dry:
        print("dry OK", lid, len(ims)); return
    for i in ims:
        t = alts[str(i["rank"])].strip()
        if html.unescape(i.get("alt_text") or "").strip() == t:  # Etsy ' -> &#39; döndürür
            continue
        r = s.post(E.API + f"/shops/{SHOP}/listings/{lid}/images",
                   data={"listing_image_id": i["listing_image_id"], "rank": i["rank"], "alt_text": t}, timeout=60)
        if r.status_code == 429:
            sys.exit("KIRMIZI: 429 — dur.")
        if r.status_code not in (200, 201):
            errs.append(f"#{i['rank']} HTTP {r.status_code}")
        time.sleep(random.uniform(8, 15))
    after = sorted(get(s, f"/listings/{lid}/images")["results"], key=lambda i: i["rank"])
    if [i["listing_image_id"] for i in after] != order:
        errs.append("KIRMIZI: görsel sırası/sayısı değişti")
    for i in after:
        if html.unescape(i.get("alt_text") or "").strip() != alts[str(i["rank"])].strip():
            errs.append(f"#{i['rank']} geri okumada farklı")
    st = jload(STATUS, {"done": {}, "skip": {}})
    rec = {"at": time.strftime("%Y-%m-%dT%H:%M:%S"), "images": len(after), "errors": errs}
    (st["skip"] if errs else st["done"])[str(lid)] = rec
    jsave(STATUS, st)
    print("GERİ OKUMA:", "TAMAM" if not errs else errs)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    {"queue": lambda: cmd_queue(), "next": lambda: cmd_next(int(a[1]) if len(a) > 1 else 20),
     "sheet": lambda: cmd_sheet(int(a[1])), "apply": lambda: cmd_apply(int(a[1]), "--dry" in a)}.get(a[0], lambda: sys.exit(__doc__))()
