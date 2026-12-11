#!/usr/bin/env python3
"""ZIP-02 — Kaynak toplama (zip-collect-sources skill'inin betik hali). Salt okuma kaynaklar → products/<slug>/.
  collect_sources.py <slug> [<slug> ...] [--no-drive] [--no-web]
Web: JSON-LD name/description/image + __NEXT_DATA__ uzun açıklama → 00_SOURCE/website_original_tr.md (birebir),
     görseller /3840/ → 01_WEBSITE_IMAGES/ (adında ai/render/ultra-realistic → possibly_ai).
Drive: embeddedfolderview ile listele, drive.usercontent ile ORİJİNAL adla indir (HEIC → 02_, MOV/MP4 → 03_), sha256.
Drive'da hiçbir şey taşınmaz/silinmez/değiştirilmez. Var olan dosya yeniden indirilmez (kaldığı yerden devam).
"""
import hashlib, html, json, pathlib, re, shutil, sys, urllib.request, datetime
ROOT = pathlib.Path(__file__).resolve().parents[2]
UA = {"User-Agent": "Mozilla/5.0 (zip-agency source collector)"}
TODAY = datetime.date.today().isoformat()

def get(url, timeout=90):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def download(url, dest):
    if dest.exists() and dest.stat().st_size > 0: return "var"
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r, open(tmp, "wb") as f:
        shutil.copyfileobj(r, f, 1 << 20)
    head = tmp.read_bytes()[:200]
    if b"<html" in head.lower() or b"<!doctype" in head.lower():
        tmp.unlink(); raise RuntimeError("HTML döndü (izin/onay sayfası?)")
    tmp.replace(dest); return "indirildi"

def ensure_folder(slug):
    d = ROOT / "products" / slug
    if not d.exists():
        shutil.copytree(ROOT / "templates/product-folder", d)
    for sub in ("00_SOURCE", "01_WEBSITE_IMAGES", "02_DRIVE_RAW_IMAGES", "03_REAL_VIDEO", "04_PRODUCT_DATA"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    return d

def web(p, d):
    url = p["website_url"]; page = get(url).decode("utf-8", "replace")
    ld = []
    for m in re.finditer(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', page, re.S):
        try:
            j = json.loads(m.group(1)); ld += j if isinstance(j, list) else [j]
        except Exception: pass
    prod = next((x for x in ld if x.get("@type") == "Product"), {})
    psd, en = {}, {}
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)
    if m:
        psd = json.loads(m.group(1)).get("props", {}).get("pageProps", {}).get("pageSpecificData") or {}
        en = next((t for t in psd.get("translations") or [] if t.get("locale") == "en"), {})
    meta_en = next((t for t in (psd.get("metaData") or {}).get("translations") or [] if t.get("locale") == "en"), {})
    def clean(h):
        t = re.sub(r"<br\s*/?>|</p>|</li>|</h\d>", "\n", html.unescape(h or ""))
        t = re.sub(r"<[^>]+>", "", t); return re.sub(r"\n\s*\n+", "\n\n", t).strip()
    imgs = prod.get("image") or []
    imgs = [imgs] if isinstance(imgs, str) else imgs
    imgs = [re.sub(r"/(\d{3,4})/", "/3840/", u, count=1) for u in imgs]
    txt = [f"# Web sitesi metni (birebir) — {p['name_tr']}", f"Kaynak: {url} · Alındı: {TODAY}", "",
           f"## name (JSON-LD)\n{prod.get('name')}", "", f"## description (JSON-LD)\n{prod.get('description')}", ""]
    txt += ["## uzun açıklama TR (pageSpecificData.description, HTML ayıklandı)", clean(psd.get("description")), "",
            f"## EN ad (site çevirisi)\n{en.get('name')}", "", "## EN açıklama (site çevirisi, HTML ayıklandı)", clean(en.get("description")), "",
            f"## EN meta açıklama\n{meta_en.get('description')}", f"EN slug: {meta_en.get('slug')}", "",
            "NOT: Sitedeki ölçü/ağırlık ifadeleri Sheet ile çelişebilir — ilan ölçüleri YALNIZ Sheet'ten (LISTING_PROMPT §2).", ""]
    (d / "00_SOURCE/website_original_tr.md").write_text("\n".join(txt), encoding="utf-8")
    rows = ["# Web sitesi görselleri", f"Kaynak: {url} · {TODAY}", "| # | Dosya | Durum | sha256 | Not |", "|---|---|---|---|---|"]
    for i, u in enumerate(imgs, 1):
        name = u.rstrip("/").split("/")[-1].split("?")[0]
        dest = d / "01_WEBSITE_IMAGES" / name
        try:
            st = download(u, dest); h = sha(dest)
        except Exception as e:
            st, h = f"HATA {e}", ""
        flag = "possibly_ai" if re.search(r"ai|render|ultra-?realistic|mockup", name, re.I) else "doğrulanmadı"
        rows.append(f"| {i} | {name} | {st} | {h[:16]} | {flag} |")
    (d / "01_WEBSITE_IMAGES/SOURCE_URLS.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return prod.get("name"), len(imgs)

def drive(p, d):
    fid = p["drive"]["folder_id"]
    page = get(f"https://drive.google.com/embeddedfolderview?id={fid}").decode("utf-8", "replace")
    entries = re.findall(r'id="entry-([A-Za-z0-9_-]{20,})".*?class="flip-entry-title">([^<]+)<', page, re.S)
    rows = ["# Drive ham dosyalar", f"Klasör: https://drive.google.com/drive/folders/{fid} · {TODAY}",
            "| Dosya | Hedef | Durum | Boyut | sha256 |", "|---|---|---|---|---|"]
    out = []
    for file_id, name in entries:
        name = html.unescape(name).strip()
        sub = "03_REAL_VIDEO" if re.search(r"\.(mov|mp4|m4v)$", name, re.I) else "02_DRIVE_RAW_IMAGES"
        dest = d / sub / name
        try:
            st = download(f"https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t", dest)
            size, h = dest.stat().st_size, sha(dest)
        except Exception as e:
            st, size, h = f"HATA {e}", 0, ""
        rows.append(f"| {name} | {sub} | {st} | {size} | {h[:16]} |"); out.append((name, st))
    (d / "02_DRIVE_RAW_IMAGES/DRIVE_FILES.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    return out

def product_json(p, d):
    data = {k: p.get(k) for k in ("id", "slug", "name_tr", "category", "website_url", "sheet_rows", "skus",
                                   "measures_raw", "measures_valid", "price_suggested_usd", "data_issues")}
    (d / "04_PRODUCT_DATA/product.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    reg = json.loads((ROOT / "operations/PRODUCT_REGISTRY.json").read_text(encoding="utf-8"))
    for slug in args:
        p = next(x for x in reg["products"] if x["slug"] == slug)
        d = ensure_folder(slug); product_json(p, d)
        if "--no-web" not in sys.argv:
            try: print(slug, "WEB", web(p, d))
            except Exception as e: print(slug, "WEB HATA", e)
        if "--no-drive" not in sys.argv:
            try: print(slug, "DRIVE", drive(p, d))
            except Exception as e: print(slug, "DRIVE HATA", e)
