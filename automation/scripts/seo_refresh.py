#!/usr/bin/env python3
"""ZIP-TASK-15 — Günlük SEO yenileme (D-052). Yalnız resmi Etsy API; canlı ilanda yalnız başlık + 13 etiket.

Kullanım (PYTHONUTF8=1):
  python seo_refresh.py pick [N=10]            -> sıradaki N aktif ilanı (en eski, son 30 günde yenilenmemiş) JSON olarak yazar
  python seo_refresh.py apply PLAN.json        -> planı uygular: yedek, doğrulama, PATCH, geri okuma, log; ilanlar arası 60–120 sn
  python seo_refresh.py rollback LISTING_ID    -> son yedekten başlık + etiketleri geri yükler

PLAN.json: [{"listing_id": 123, "title": "... (opsiyonel, yoksa değişmez)", "tags": [13 etiket], "reason": "kısa"}]
Açıklama, fiyat, varyant, görsel, bölüm DEĞİŞMEZ.
"""
import json, os, random, re, sys, time, datetime, pathlib, shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_draft as ed  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
LOG = ROOT / "operations" / "seo" / "SEO_REFRESH_LOG.jsonl"
BACKUP = ROOT / "reports" / "seo" / "backup"
MAX_PER_DAY = 10
SOLD = {4630628997, 4630639250}  # satış almış ilanlar korunur (güncelle: yeni satışlarda ekle)
RISKY = [r"\b(14k|18k|22k)\b", r"\bsolid gold\b", r"\b(real|pure) gold\b", r"\b(certified|certificate|hallmarked)\b",
         r"\bhypoallergenic\b", r"\bnickel[- ]free\b", r"\bguaranteed?\b"]


def today():
    return datetime.date.today().isoformat()


def log_rows():
    if not LOG.exists():
        return []
    return [json.loads(l) for l in LOG.read_text(encoding="utf-8").splitlines() if l.strip()]


def active(c):
    out, off = [], 0
    while True:
        d = c.ok("GET", f"/shops/{ed.SHOP}/listings", params={"state": "active", "limit": 100, "offset": off})
        out += d["results"]
        if len(d["results"]) < 100:
            return out
        off += 100


def pick(n):
    c = ed.Client()
    done = log_rows()
    recent = {r["listing_id"] for r in done if r.get("status") == "OK" and
              (datetime.date.today() - datetime.date.fromisoformat(r["date"])).days < 30}
    today_n = sum(1 for r in done if r.get("date") == today() and r.get("status") == "OK")
    n = max(0, min(n, MAX_PER_DAY - today_n))
    # "Zararı olmayacak" sıra: ≥14 gün yaşlı, satış almamış, en az görüntülenenden başla; en iyi 15 ilan korunur.
    allx = active(c)
    top = {x["listing_id"] for x in sorted(allx, key=lambda x: -(x.get("views") or 0))[:15]}
    cutoff = time.time() - 14 * 86400
    rows = sorted((x for x in allx if x["listing_id"] not in recent and x["listing_id"] not in top
                   and x["listing_id"] not in SOLD and x["original_creation_timestamp"] < cutoff),
                  key=lambda x: ((x.get("views") or 0), x["original_creation_timestamp"]))
    sel = [{"listing_id": x["listing_id"], "title": x["title"], "tags": x.get("tags") or [], "views": x.get("views"),
            "num_favorers": x.get("num_favorers"), "url": x.get("url", "").split("?")[0]} for x in rows[:n]]
    print(json.dumps({"today_done": today_n, "pick": sel}, ensure_ascii=False, indent=2))


def validate(item):
    errs = []
    tags = item.get("tags") or []
    if len(tags) != 13: errs.append(f"{len(tags)} etiket (13 olmalı)")
    errs += [f"etiket >20: {t}" for t in tags if len(t) > 20]
    if len({t.lower().strip() for t in tags}) != len(tags): errs.append("mükerrer etiket")
    errs += [f"etikette yasak karakter: {t}" for t in tags if re.search(r"[^\w\s'&-]", t)]
    t = item.get("title")
    if t is not None:
        if len(t) > 140: errs.append(f"başlık {len(t)} karakter")
        if len(t.split()) > 15: errs.append(f"başlık {len(t.split())} kelime")
    blob = " ".join([t or ""] + tags)
    errs += [f"riskli ifade: {r}" for r in RISKY if re.search(r, blob, re.I)]
    return errs


def append_log(row):
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def apply(plan_path):
    plan = json.loads(pathlib.Path(plan_path).read_text(encoding="utf-8"))
    today_n = sum(1 for r in log_rows() if r.get("date") == today() and r.get("status") == "OK")
    if today_n + len(plan) > MAX_PER_DAY:
        sys.exit(f"DUR: bugün {today_n} yapıldı, plan {len(plan)} — günlük sınır {MAX_PER_DAY}")
    bad = {i["listing_id"]: validate(i) for i in plan if validate(i)}
    if bad:
        sys.exit("DUR: doğrulama hatası " + json.dumps(bad, ensure_ascii=False))
    c = ed.Client()
    BACKUP.mkdir(parents=True, exist_ok=True)
    for k, item in enumerate(plan):
        lid = item["listing_id"]
        cur = c.ok("GET", f"/listings/{lid}")
        if cur.get("state") != "active":
            append_log({"date": today(), "listing_id": lid, "status": "SKIP_NOT_ACTIVE"}); continue
        bk = BACKUP / f"{lid}_{today()}.json"
        bk.write_text(json.dumps({"listing_id": lid, "title": cur["title"], "tags": cur.get("tags")}, ensure_ascii=False, indent=2), encoding="utf-8")
        upd = {"tags": ",".join(item["tags"])}
        if item.get("title"):
            upd["title"] = item["title"]
        c.ok("PATCH", f"/shops/{ed.SHOP}/listings/{lid}", data=upd)
        rb = c.ok("GET", f"/listings/{lid}")
        ok = [t.lower() for t in rb.get("tags", [])] == [t.lower() for t in item["tags"]] and \
             (not item.get("title") or rb["title"].strip() == item["title"].strip()) and rb.get("state") == "active"
        append_log({"date": today(), "listing_id": lid, "status": "OK" if ok else "READBACK_MISMATCH",
                    "title_changed": bool(item.get("title")), "old_title": cur["title"], "new_title": rb["title"],
                    "old_tags": cur.get("tags"), "new_tags": rb.get("tags"), "reason": item.get("reason", ""), "backup": str(bk.relative_to(ROOT))})
        print(lid, "OK" if ok else "READBACK_MISMATCH", flush=True)
        if not ok:
            sys.exit("DUR: geri okuma uyuşmadı — rollback ile kontrol et")
        if k < len(plan) - 1:
            time.sleep(random.randint(60, 120))


def rollback(lid):
    files = sorted(BACKUP.glob(f"{lid}_*.json"))
    if not files:
        sys.exit("yedek yok")
    b = json.loads(files[-1].read_text(encoding="utf-8"))
    c = ed.Client()
    c.ok("PATCH", f"/shops/{ed.SHOP}/listings/{lid}", data={"title": b["title"], "tags": ",".join(b["tags"])})
    append_log({"date": today(), "listing_id": int(lid), "status": "ROLLBACK", "backup": str(files[-1].relative_to(ROOT))})
    print("geri yüklendi", files[-1].name)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "pick":
        pick(int(a[1]) if len(a) > 1 else MAX_PER_DAY)
    elif a[0] == "apply":
        apply(a[1])
    elif a[0] == "rollback":
        rollback(a[1])
    else:
        sys.exit(__doc__)
