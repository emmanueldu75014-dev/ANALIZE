"""Helper API Trendtrack (clé TRENDTRACK_API_KEY dans .env).

1 crédit par ligne renvoyée sur les endpoints mesurés ; /v1/me, /v1/usage, /v1/lookup gratuits.
Doc complète : https://docs.trendtrack.io/docs/llms-full.txt
"""
import json
import os
import ssl
import time
import urllib.error
import urllib.parse
import urllib.request

import certifi

BASE = "https://api.trendtrack.io"
_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(_KIT, ".env")   # .env à la racine du kit
ENV_PATHS = [ENV_PATH]
if os.path.exists(os.path.join(os.path.dirname(_KIT), "CLAUDE.md")):   # kit rangé dans un projet : .env du projet
    ENV_PATHS.append(os.path.join(os.path.dirname(_KIT), ".env"))
SSL_CTX = ssl.create_default_context(cafile=certifi.where())
credits_restants = None


def _key():
    for chemin in ENV_PATHS:
        if not os.path.exists(chemin):
            continue
        for ligne in open(chemin, encoding="utf-8"):
            if ligne.startswith("TRENDTRACK_API_KEY="):
                val = ligne.split("=", 1)[1].strip().strip('"').strip("'")
                if val:
                    return val
    if os.environ.get("TRENDTRACK_API_KEY"):   # dans le cloud : variable de l'environnement
        return os.environ["TRENDTRACK_API_KEY"]
    raise SystemExit("TRENDTRACK_API_KEY absente du .env")


def request(path, params=None, body=None, method=None, tries=4):
    global credits_restants
    url = BASE + path + ("?" + urllib.parse.urlencode(params, doseq=True) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method or ("POST" if data else "GET"))
    req.add_header("Authorization", "Bearer " + _key())
    if data:
        req.add_header("Content-Type", "application/json")
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=60, context=SSL_CTX) as resp:
                credits_restants = resp.headers.get("x-credits-remaining", credits_restants)
                return json.loads(resp.read() or b"{}")
        except urllib.error.HTTPError as err:
            if err.code == 429 and attempt < tries - 1:
                time.sleep(float(err.headers.get("retry-after") or 3) * (attempt + 1))
                continue
            raise SystemExit("HTTP %s sur %s\n%s" % (err.code, url, err.read()[:800].decode("utf-8", "replace")))


def lookup(q):
    return request("/v1/lookup", {"q": q, "type": "auto"})


def emails_query(**filtres):
    return request("/v1/emails/query", body=filtres)


def shop_emails(shop_id, **params):
    return request(f"/v1/shops/{shop_id}/emails", params)


def email_html(email_id):
    return request(f"/v1/emails/{email_id}/html")
