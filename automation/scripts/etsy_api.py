"""Zip Jewelry — Etsy Open API v3 bağlantı aracı (D-030).

Anahtarlar ve refresh token YALNIZ Windows Kimlik Bilgisi Yöneticisi'nde
(keyring, servis adı "zip-etsy-api") tutulur; hiçbir dosyaya yazılmaz,
ekrana basılmaz. Access token yalnız bellekte yaşar.

Komutlar (Samet kendi PowerShell'inde çalıştırır):
  python etsy_api.py setup      -> keystring + shared secret'ı kasaya gir (gizli giriş)
  python etsy_api.py auth       -> Etsy izin sayfası; "Allow" sonrası refresh token kasaya
  python etsy_api.py whoami     -> bağlantı testi: kullanıcı id + mağaza adı/id (salt okuma)
  python etsy_api.py status     -> kasada hangi kayıtların olduğunu söyler (değer göstermez)

Kapsam: listings_r listings_w shops_r. Yayın (state=active) bu araçta YOK (D-021).
"""
import base64
import hashlib
import http.server
import secrets
import sys
import threading
import urllib.parse
import webbrowser

import keyring
import requests

SERVICE = "zip-etsy-api"
SCOPES = "listings_r listings_w shops_r transactions_r"  # transactions_r: D-047 sipariş okuma (salt okuma)
AUTH_URL = "https://www.etsy.com/oauth/connect"
TOKEN_URL = "https://api.etsy.com/v3/public/oauth/token"
API = "https://api.etsy.com/v3/application"
REDIRECT = "http://localhost:3003/oauth/redirect"
TIMEOUT = 30


def _get(name):
    return keyring.get_password(SERVICE, name)


def _set(name, value):
    keyring.set_password(SERVICE, name, value)


def _need(name):
    v = _get(name)
    if not v:
        sys.exit(f"Kasada '{name}' yok. Önce: python etsy_api.py setup / auth")
    return v


def api_key_header():
    return {"x-api-key": f"{_need('keystring')}:{_need('shared_secret')}"}


def _clipboard(clear=False):
    import subprocess
    v = subprocess.run(["powershell", "-NoProfile", "-Command", "Get-Clipboard -Raw"],
                       capture_output=True, text=True, encoding="utf-8").stdout or ""
    if clear:
        subprocess.run("cmd /c \"echo off | clip\"", shell=True)
    return v.strip()


def cmd_setup():
    print("Anahtarlar panodan (kopyala) okunur; hiçbir şey yazmana gerek yok.")
    input("1) Etsy sayfasında KEYSTRING'i kopyala (Ctrl+C), sonra buraya dönüp YAPIŞTIRMADAN yalnız Enter'a bas...")
    ks = _clipboard()
    if not (10 <= len(ks) <= 40) or not ks.isalnum():
        sys.exit(f"Panodaki değer keystring'e benzemiyor ({len(ks)} karakter). Hiçbir şey kaydedilmedi; tekrar dene.")
    print(f"   Keystring alındı: {ks}")
    input("2) Şimdi SHARED SECRET'ı kopyala (göz simgesi -> Ctrl+C), sonra YAPIŞTIRMADAN yalnız Enter'a bas...")
    ss = _clipboard(clear=True)
    if not (6 <= len(ss) <= 80) or " " in ss or ss == ks:
        sys.exit(f"Panodaki değer shared secret'a benzemiyor ({len(ss)} karakter). Hiçbir şey kaydedilmedi; tekrar dene.")
    print(f"   Shared secret alındı ({len(ss)} karakter, gösterilmiyor). Pano temizlendi.")
    _set("keystring", ks)
    _set("shared_secret", ss)
    print("Kaydedildi: Windows Kimlik Bilgisi Yöneticisi -> zip-etsy-api")


def _pkce():
    verifier = secrets.token_urlsafe(64)[:96]
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip("=")
    return verifier, challenge


def _wait_for_code(expected_state):
    u = urllib.parse.urlparse(REDIRECT)
    result = {}

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            result.update({k: v[0] for k, v in q.items()})
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("Tamam, bu sekmeyi kapatabilirsin.".encode("utf-8"))

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer((u.hostname, u.port), H)
    t = threading.Thread(target=srv.handle_request, daemon=True)
    t.start()
    t.join(timeout=600)
    srv.server_close()
    if not result:
        sys.exit("10 dakika içinde dönüş gelmedi; tekrar dene.")
    if result.get("state") != expected_state:
        sys.exit("Güvenlik kontrolü (state) tutmadı; tekrar dene.")
    if "error" in result:
        sys.exit(f"Etsy izni vermedi: {result.get('error')}")
    return result["code"]


def cmd_auth():
    ks = _need("keystring")
    verifier, challenge = _pkce()
    state = secrets.token_urlsafe(16)
    url = AUTH_URL + "?" + urllib.parse.urlencode({
        "response_type": "code",
        "client_id": ks,
        "redirect_uri": REDIRECT,
        "scope": SCOPES,
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
    }, quote_via=urllib.parse.quote)
    print("Chrome'da Etsy izin sayfası açılıyor. 'Allow access' de.")
    import os, subprocess
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if os.path.exists(chrome):
        subprocess.Popen([chrome, url])
    else:
        webbrowser.open(url)
    print("Sayfa açılmazsa bu adresi Chrome'a yapıştır:\n" + url)
    code = _wait_for_code(state)
    r = requests.post(TOKEN_URL, data={
        "grant_type": "authorization_code",
        "client_id": ks,
        "redirect_uri": REDIRECT,
        "code": code,
        "code_verifier": verifier,
    }, timeout=TIMEOUT)
    if r.status_code != 200:
        sys.exit(f"Token alınamadı: HTTP {r.status_code}")
    j = r.json()
    _set("refresh_token", j["refresh_token"])
    _set("user_id", j["access_token"].split(".")[0])
    print("Bağlantı kuruldu; refresh token kasaya kaydedildi. Test: python etsy_api.py whoami")


def access_token():
    r = requests.post(TOKEN_URL, data={
        "grant_type": "refresh_token",
        "client_id": _need("keystring"),
        "refresh_token": _need("refresh_token"),
    }, timeout=TIMEOUT)
    if r.status_code != 200:
        sys.exit(f"Token yenilenemedi (HTTP {r.status_code}). 'auth' adımını tekrarla.")
    j = r.json()
    if j.get("refresh_token"):
        _set("refresh_token", j["refresh_token"])
    return j["access_token"]


def session():
    s = requests.Session()
    s.headers.update(api_key_header())
    s.headers["Authorization"] = f"Bearer {access_token()}"
    return s


def cmd_whoami():
    s = session()
    uid = _need("user_id")
    r = s.get(f"{API}/users/{uid}/shops", timeout=TIMEOUT)
    print("HTTP", r.status_code)
    if r.status_code == 200:
        j = r.json()
        shop = j["results"][0] if "results" in j else j
        print("Mağaza:", shop.get("shop_name"), "| shop_id:", shop.get("shop_id"),
              "| aktif ilan:", shop.get("listing_active_count"))
    else:
        print(r.text[:300])


def cmd_status():
    for n in ("keystring", "shared_secret", "refresh_token", "user_id"):
        print(f"{n:14}", "VAR" if _get(n) else "yok")


SHOP_ID = 69025182


def cmd_get(path, out=None):
    """Salt okuma GET. path: /application sonrası, örn. /listings/123/inventory. {shop} -> SHOP_ID."""
    import json
    s = session()
    r = s.get(API + path.replace("{shop}", str(SHOP_ID)), timeout=TIMEOUT)
    body = r.json() if r.headers.get("content-type", "").startswith("application/json") else r.text
    if out:
        with open(out, "w", encoding="utf-8") as f:
            json.dump(body, f, ensure_ascii=False, indent=2)
        print("HTTP", r.status_code, "->", out)
    else:
        print("HTTP", r.status_code)
        print(json.dumps(body, ensure_ascii=False, indent=2)[:4000])


if __name__ == "__main__":
    cmds = {"setup": cmd_setup, "auth": cmd_auth, "whoami": cmd_whoami, "status": cmd_status}
    if len(sys.argv) >= 3 and sys.argv[1] == "get":
        cmd_get(*sys.argv[2:4])
    elif len(sys.argv) != 2 or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    else:
        cmds[sys.argv[1]]()
