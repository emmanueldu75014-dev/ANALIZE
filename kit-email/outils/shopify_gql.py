"""Client GraphQL Admin Shopify (une boutique).

Deux façons de se connecter (dans .env, ou dans les variables de l'environnement cloud) :
- app créée dans le Dev Dashboard de Shopify (seule méthode possible depuis janvier 2026) :
  SHOPIFY_STORE_DOMAIN (xxx.myshopify.com), SHOPIFY_CLIENT_ID et SHOPIFY_CLIENT_SECRET.
  Le script demande lui-même un jeton valable 24 h (méthode « client credentials ») et ne l'affiche jamais.
- ancienne app personnalisée créée dans l'admin avant 2026 : SHOPIFY_STORE_DOMAIN et SHOPIFY_ACCESS_TOKEN
  (shpat_…). Si SHOPIFY_ACCESS_TOKEN est rempli, il est utilisé en priorité.

    import sys; sys.path.insert(0, "outils")
    from shopify_gql import gql
    gql("{ shop { name } }")
"""
import json
import time
import urllib.error
import urllib.parse
import urllib.request

from _env import env, SSL

VERSION = "2026-07"
_jeton = {"valeur": "", "expire": 0.0}


def jeton():
    """Jeton Admin API : l'ancien jeton s'il existe, sinon un jeton de 24 h demandé avec l'app du Dev Dashboard."""
    ancien = env("SHOPIFY_ACCESS_TOKEN", obligatoire=False)
    if ancien:
        return ancien
    if _jeton["valeur"] and time.time() < _jeton["expire"] - 60:
        return _jeton["valeur"]
    client_id = env("SHOPIFY_CLIENT_ID", obligatoire=False)
    secret = env("SHOPIFY_CLIENT_SECRET", obligatoire=False)
    if not (client_id and secret):
        raise SystemExit("Shopify : renseignez SHOPIFY_CLIENT_ID et SHOPIFY_CLIENT_SECRET (app du Dev Dashboard), "
                         "ou SHOPIFY_ACCESS_TOKEN (ancienne app créée avant 2026).")
    corps = urllib.parse.urlencode({"grant_type": "client_credentials", "client_id": client_id,
                                    "client_secret": secret}).encode()
    req = urllib.request.Request(f"https://{env('SHOPIFY_STORE_DOMAIN')}/admin/oauth/access_token",
                                 data=corps, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with urllib.request.urlopen(req, timeout=30, context=SSL) as r:
            rep = json.loads(r.read())
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"Shopify a refusé la demande de jeton ({e.code}) : {detail}") from None
    _jeton["valeur"] = rep["access_token"]
    _jeton["expire"] = time.time() + float(rep.get("expires_in", 86399))
    return _jeton["valeur"]


def gql(query, variables=None):
    url = f"https://{env('SHOPIFY_STORE_DOMAIN')}/admin/api/{VERSION}/graphql.json"
    req = urllib.request.Request(url, data=json.dumps({"query": query, "variables": variables or {}}).encode(), method="POST")
    req.add_header("X-Shopify-Access-Token", jeton())
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req, timeout=60, context=SSL) as r:
        body = json.loads(r.read())
    if body.get("errors"):
        raise RuntimeError(body["errors"])
    return body["data"]
