"""Lecture des clés. Les clés ne quittent jamais le fichier .env ni l'environnement.

Ordre de recherche :
1. `.env` à la racine du kit ;
2. `.env` à la racine du projet qui contient le kit (dossier parent qui a un CLAUDE.md) ;
3. les variables d'environnement (c'est ce qui sert dans le cloud, où il n'y a pas de .env).
"""
import os
import pathlib
import ssl

RACINE = pathlib.Path(__file__).resolve().parents[1]
ENV = RACINE / ".env"
FICHIERS_ENV = [ENV]
if (RACINE.parent / "CLAUDE.md").exists():
    FICHIERS_ENV.append(RACINE.parent / ".env")

try:  # le Python de python.org n'a pas les certificats du système
    import certifi
    SSL = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL = ssl.create_default_context()


def _lire(fichier):
    vals = {}
    if fichier.exists():
        for raw in fichier.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.removeprefix("export ").partition("=")
                vals[k.strip()] = v.strip().strip('"').strip("'")
    return vals


def env(nom, obligatoire=True):
    val = ""
    for fichier in FICHIERS_ENV:
        val = _lire(fichier).get(nom, "")
        if val:
            break
    val = val or os.environ.get(nom, "")
    if obligatoire and not val:
        raise SystemExit(f"{nom} manquante : copiez .env.example en .env (dans le kit ou à la racine de votre "
                         f"projet) et remplissez-la, ou ajoutez-la aux variables de l'environnement cloud.")
    return val
