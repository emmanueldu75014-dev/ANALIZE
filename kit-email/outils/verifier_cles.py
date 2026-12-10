#!/usr/bin/env python3
"""Vérifie que chaque clé du .env fonctionne, sans rien modifier et sans afficher les clés.

    python3 outils/verifier_cles.py
"""
import json
import urllib.request

from _env import env, SSL


def essai(nom, fn):
    try:
        print(f"OK    {nom} : {fn()}")
    except SystemExit as e:
        print(f"--    {nom} : {e}")
    except Exception as e:  # noqa: BLE001
        print(f"ERR   {nom} : {type(e).__name__} {str(e)[:160]}")


def klaviyo():
    import klaviyo_api as k
    a = k.get("accounts/")["data"][0]["attributes"]["contact_information"]
    return f'compte « {a.get("organization_name")} », expéditeur {a.get("default_sender_email")}'


def shopify():
    from shopify_gql import gql
    s = gql("{ shop { name currencyCode ianaTimezone } }")["shop"]
    return f'boutique « {s["name"]} » ({s["currencyCode"]}, {s["ianaTimezone"]})'


def kie():
    if not env("KIE_API_KEY", obligatoire=False):
        return "non renseignée (facultative : génération d'images)"
    import kie_api
    return f"{kie_api.credits()} crédits"


def trendtrack():
    cle = env("TRENDTRACK_API_KEY", obligatoire=False)
    if not cle:
        return "non renseignée (facultative : veille des emails concurrents)"
    req = urllib.request.Request("https://api.trendtrack.io/v1/usage", headers={"Authorization": "Bearer " + cle})
    with urllib.request.urlopen(req, timeout=30, context=SSL) as r:
        q = json.loads(r.read())["includedQuota"]
    return f'{q["remaining"]} crédits restants sur {q["limit"]}'


if __name__ == "__main__":
    essai("Klaviyo", klaviyo)
    essai("Shopify", shopify)
    essai("kie.ai", kie)
    essai("Trendtrack", trendtrack)
