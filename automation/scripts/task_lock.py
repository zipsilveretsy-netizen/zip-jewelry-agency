#!/usr/bin/env python3
"""Ürün görev kilidi ve Etsy canlı kilidi. Değişiklikten sonra git commit + push ŞART (paylaşım için).

  task_lock.py claim   <task_id> --owner NAME      # görevi üstlen (başkasında kilitliyse reddeder)
  task_lock.py release <task_id> --owner NAME [--status DONE] [--note "..."]
  task_lock.py list
  task_lock.py etsy-lock   --owner NAME --reason "..."
  task_lock.py etsy-unlock --owner NAME
"""
import json, sys, datetime, pathlib, argparse
ROOT = pathlib.Path(__file__).resolve().parents[2]
TQ, LOCK = ROOT / "operations/TASK_QUEUE.json", ROOT / "operations/ETSY_LIVE_LOCK.json"
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

def load(p): return json.loads(p.read_text(encoding="utf-8"))
def save(p, d):
    """Güvenli yazma: .bak kopyası + .tmp dosyası + atomik taşıma (D-006)."""
    import shutil, os
    if p.exists(): shutil.copy2(p, p.with_suffix(p.suffix + ".bak"))
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, p)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cmd"); ap.add_argument("task_id", nargs="?")
    ap.add_argument("--owner"); ap.add_argument("--status"); ap.add_argument("--note"); ap.add_argument("--reason")
    a = ap.parse_args()
    if a.cmd == "list":
        for t in load(TQ)["tasks"]:
            print(f"{t['task_id']} {t['product_slug']:<28} {t['stage']:<20} {t['status']:<12} lock={t.get('locked_by')}")
        print("ETSY_LIVE_LOCK:", load(LOCK)); return
    if not a.owner: sys.exit("--owner gerekli")
    if a.cmd in ("claim", "release"):
        q = load(TQ); t = next((x for x in q["tasks"] if x["task_id"] == a.task_id), None)
        if not t: sys.exit("Görev bulunamadı")
        if a.cmd == "claim":
            if t.get("locked_by") and t["locked_by"] != a.owner:
                sys.exit(f"RED: {a.task_id} zaten {t['locked_by']} tarafından kilitli ({t['locked_at']})")
            busy = [x for x in q["tasks"] if x["product_slug"] == t["product_slug"] and x.get("locked_by") and x["locked_by"] != a.owner]
            if busy: sys.exit(f"RED: Aynı ürün başka üyede kilitli: {[(b['task_id'], b['locked_by']) for b in busy]}")
            if t.get("etsy_live") and not t.get("approval_id"): sys.exit("RED: Canlı Etsy işi onay ID'si olmadan alınamaz")
            t.update(locked_by=a.owner, locked_at=now(), status="IN_PROGRESS", assigned_to=a.owner)
        else:
            if t.get("locked_by") != a.owner: sys.exit("RED: Kilit sizde değil")
            t.update(locked_by=None, locked_at=None, status=a.status or t["status"])
            if a.note: t.setdefault("log", []).append({"at": now(), "by": a.owner, "note": a.note})
        q["updated"] = now(); save(TQ, q); print("OK — şimdi git commit + push yapın.")
    elif a.cmd == "etsy-lock":
        l = load(LOCK)
        if l["locked"] and l["owner"] != a.owner:
            exp_at = datetime.datetime.fromisoformat(l["expires"]) if l.get("expires") else None
            if exp_at and exp_at > datetime.datetime.now(datetime.timezone.utc):
                sys.exit(f"RED: Etsy kilidi {l['owner']} tarafında ({l['reason']}, {l['since']})")
            log = ROOT / "logs/ETSY_OPS_LOG.md"
            with log.open("a", encoding="utf-8") as f: f.write(f"- {now()} yarım kalan kilit devralındı: {json.dumps(l, ensure_ascii=False)}\n")
            print("UYARI: 2 saatten eski kilit devralındı; yarım kalan işin Etsy durumunu kontrol edin.")
        exp = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=2)).isoformat(timespec="seconds")
        save(LOCK, {"locked": True, "owner": a.owner, "reason": a.reason, "since": now(), "expires": exp}); print("OK — push başarılı olmadan kilit sizin değildir.")
    elif a.cmd == "etsy-unlock":
        l = load(LOCK)
        if l["locked"] and l["owner"] != a.owner: sys.exit("RED: Kilit sizde değil")
        save(LOCK, {"locked": False, "owner": None, "reason": None, "since": None, "expires": None}); print("OK")

if __name__ == "__main__": main()
