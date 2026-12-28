"""D-053: Etsy ilanlarına 10 dil çevirisi yazar (resmi API, listings/{id}/translations/{lang}).

Çeviri belleği (TM): operations/translations/tm/<lang>.json  {İngilizce paragraf: çeviri}
  Ortak paragraflar (iade, kargo, bakım, ölçü rehberi...) bir kez çevrilir, tüm ilanlarda kullanılır.
İlan işi: operations/translations/work/<id>.json
  {"listing_id": 1, "langs": {"de": {"title": "...", "tags": [...], "para": {"<EN paragraf>": "<çeviri>"}}}}
  "para" yalnız TM'de olmayan paragrafları içerir; push sırasında TM'ye eklenir.

Kullanım:
  python listing_translate.py plan <id>          -> work/<id>.todo.json: başlık, etiketler, TM'de eksik paragraflar (dil başına)
  python listing_translate.py push <id> [--dry] [--force: metin güncellendiyse 10 dili yeniden yaz]  -> açıklamayı TM + work'ten kurar, doğrular, 10 dili yazar, geri okur
  python listing_translate.py next [N]           -> sıradaki çevrilmemiş N ilan (öncelik: favori/görüntülenme)

Kurallar: İngilizce metne dokunmaz. Etiket <=20 karakter, en çok 13, tekrar yok. Başlık <=140.
İnsan hızı (Samet 2026-12-25 "bot algılamasın"): diller arası rastgele 20-60 sn bekleme.
Durum: operations/translations/STATUS.json. JSON yazımı .bak -> .tmp -> taşı (11b).
"""
import html, json, os, random, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import etsy_draft as ed

ROOT = ed.ROOT
LANGS = ["nl", "fr", "de", "it", "ja", "pl", "pt", "ru", "es", "sv"]
TDIR = os.path.join(ROOT, "operations", "translations")
STATUS = os.path.join(TDIR, "STATUS.json")


def jload(p, default):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def save_json(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if os.path.exists(p):
        shutil.copy(p, p + ".bak")
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def paras(desc):
    return [x.strip() for x in html.unescape(desc).split("\n\n") if x.strip()]


def tm(lang):
    return jload(os.path.join(TDIR, "tm", f"{lang}.json"), {})


def get_listing(c, lid):
    return c.ok("GET", f"/listings/{lid}")


def plan(c, lid):
    l = get_listing(c, lid)
    ps = paras(l["description"])
    todo = {"listing_id": int(lid), "title": html.unescape(l["title"]), "tags": l["tags"], "missing": {}}
    for lang in LANGS:
        t = tm(lang)
        todo["missing"][lang] = [p for p in ps if p not in t]
    save_json(os.path.join(TDIR, "work", f"{lid}.todo.json"), todo)
    n = {k: len(v) for k, v in todo["missing"].items()}
    print(lid, todo["title"][:70], "| paragraf:", len(ps), "| eksik:", n)


def build(lid, l, work):
    ps = paras(l["description"])
    out, errs = {}, []
    for lang in LANGS:
        w = work["langs"].get(lang)
        if not w:
            errs.append(f"{lang}: work yok"); continue
        t = tm(lang); t.update(w.get("para", {}))
        miss = [p[:50] for p in ps if p not in t]
        if miss:
            errs.append(f"{lang}: çevrilmemiş paragraf {len(miss)}: {miss[:2]}"); continue
        desc = "\n\n".join(t[p] for p in ps)
        tags = w["tags"]
        if not w.get("title") or len(w["title"]) > 140:
            errs.append(f"{lang}: başlık boş/uzun")
        if len(tags) > 13 or any(len(x) > 20 or not x.strip() for x in tags):
            errs.append(f"{lang}: etiket hatası {[x for x in tags if len(x) > 20]}")
        if len(set(x.lower() for x in tags)) != len(tags):
            errs.append(f"{lang}: tekrar eden etiket")
        if any(ch in x for x in tags for ch in ",&"):
            errs.append(f"{lang}: etikette yasak karakter")
        out[lang] = {"title": w["title"], "description": desc, "tags": tags}
    return out, errs


def push(c, lid, dry=False, force=False):
    work = jload(os.path.join(TDIR, "work", f"{lid}.json"), None)
    if not work:
        sys.exit(f"work/{lid}.json yok")
    l = get_listing(c, lid)
    out, errs = build(lid, l, work)
    if errs:
        sys.exit("DOĞRULAMA HATASI:\n" + "\n".join(errs))
    # yeni paragrafları TM'ye ekle
    for lang in LANGS:
        newp = work["langs"][lang].get("para", {})
        if newp:
            t = tm(lang); t.update(newp)
            save_json(os.path.join(TDIR, "tm", f"{lang}.json"), t)
    if dry:
        print("dry OK", lid, {k: len(v["description"]) for k, v in out.items()}); return
    st = jload(STATUS, {"done": {}})
    if force:  # metin güncellendi: tüm dilleri yeniden yaz (2026-12-28 düzeltme)
        st["done"][str(lid)] = []
    done = st["done"].setdefault(str(lid), [])
    todo_langs = [x for x in LANGS if x not in done]
    for i, lang in enumerate(todo_langs):
        t = out[lang]
        body = {"title": t["title"], "description": t["description"], "tags": ",".join(t["tags"])}
        cur = c.call("GET", f"/shops/{ed.SHOP}/listings/{lid}/translations/{lang}").json()
        method = "PUT" if cur.get("title") else "POST"
        r = c.call(method, f"/shops/{ed.SHOP}/listings/{lid}/translations/{lang}", data=body)
        if r.status_code not in (200, 201):
            sys.exit(f"{lid} {lang}: HTTP {r.status_code} {r.text[:300]}")
        back = c.ok("GET", f"/shops/{ed.SHOP}/listings/{lid}/translations/{lang}")
        if html.unescape(back.get("title") or "") != t["title"] or len(back.get("tags") or []) != len(t["tags"]):
            sys.exit(f"{lid} {lang}: geri okuma uyuşmadı: {back.get('title')!r}")
        done.append(lang)
        st["done"][str(lid)] = done
        st.setdefault("log", []).append({"id": lid, "lang": lang, "at": ed.now(), "m": method})
        save_json(STATUS, st)
        print(f"{lid} {lang} OK ({method})", flush=True)
        if i < len(todo_langs) - 1:
            time.sleep(random.uniform(20, 60))
    print(f"{lid}: {len(done)}/10 dil tamam")


def nxt(n):
    allv = jload(os.path.join(TDIR, "src", "all_active.json"), [])
    st = jload(STATUS, {"done": {}})
    rest = [l for l in allv if len(st["done"].get(str(l["listing_id"]), [])) < 10]
    rest.sort(key=lambda l: -((l.get("num_favorers") or 0) * 20 + (l.get("views") or 0)))
    for l in rest[:n]:
        print(l["listing_id"], l["title"][:70])
    print(f"kalan: {len(rest)} / {len(allv)}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "next":
        nxt(int(sys.argv[2]) if len(sys.argv) > 2 else 10); sys.exit()
    c = ed.Client()
    if cmd == "plan":
        plan(c, sys.argv[2])
    elif cmd == "push":
        push(c, sys.argv[2], dry="--dry" in sys.argv, force="--force" in sys.argv)
