"""Client REST Klaviyo (un compte). Clé KLAVIYO_PRIVATE_KEY dans .env.

    import sys; sys.path.insert(0, "outils")
    import klaviyo_api as k
    k.get("accounts/")
    for f in k.get_all("flows/"): ...
    k.request("segments/", method="POST", body={...})
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from _env import env, SSL

BASE = "https://a.klaviyo.com/api/"
REVISION = "2026-07-15"


def request(path, params=None, method="GET", body=None, tries=4):
    url = BASE + path.lstrip("/")
    if not url.endswith("/") and "?" not in url:
        url += "/"
    if params:
        url += "?" + urllib.parse.urlencode(params, safe="(),[]-\"'")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", "Klaviyo-API-Key " + env("KLAVIYO_PRIVATE_KEY"))
    req.add_header("revision", REVISION)
    req.add_header("accept", "application/vnd.api+json")
    if data:
        req.add_header("content-type", "application/vnd.api+json")
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=60, context=SSL) as resp:
                return json.loads(resp.read() or b"{}")
        except urllib.error.HTTPError as err:
            payload = err.read().decode("utf-8", "replace")
            if err.code == 429 and attempt < tries - 1:          # trop de requêtes : on attend
                time.sleep(float(err.headers.get("Retry-After") or 3) * (attempt + 1))
                continue
            raise SystemExit(f"HTTP {err.code} sur {url}\n{payload[:1200]}")
    raise SystemExit(f"échec après {tries} tentatives : {url}")


def get(path, params=None):
    return request(path, params)


def get_all(path, params=None, limit=None):
    """Toutes les pages d'une liste (pagination par curseur)."""
    out, nxt = [], None
    while True:
        r = request(nxt[len(BASE):] if nxt else path, None if nxt else params)
        out += r.get("data", [])
        nxt = (r.get("links") or {}).get("next")
        if not nxt or (limit and len(out) >= limit):
            return out[:limit] if limit else out


def metric_id(nom, integration="Shopify"):
    """Id d'une métrique par son nom (« Placed Order », « Opened Email »…), celle de Shopify en priorité."""
    ms = [m for m in get_all("metrics/") if m["attributes"]["name"] == nom]
    ms.sort(key=lambda m: ((m["attributes"].get("integration") or {}).get("name") != integration))
    return ms[0]["id"] if ms else None
