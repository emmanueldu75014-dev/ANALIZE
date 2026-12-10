"""Petit client REST kie.ai — lit la cle dans .env, jamais ailleurs.

Usage:
    from kie_api import credits, upload, generate
    print(credits())
    urls = [upload("photo.jpg"), upload("modele.png")]
    res = generate("nano-banana-pro", {"prompt": "...", "image_input": urls})
"""
import json
import os
import time

import requests

BASE = "https://api.kie.ai/api/v1/"
UPLOAD_URL = "https://kieai.redpandaai.co/api/file-stream-upload"
_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(_KIT, ".env")   # .env à la racine du kit
ENV_PATHS = [ENV_PATH]
if os.path.exists(os.path.join(os.path.dirname(_KIT), "CLAUDE.md")):   # kit rangé dans un projet : .env du projet
    ENV_PATHS.append(os.path.join(os.path.dirname(_KIT), ".env"))


def _load_env():
    for chemin in ENV_PATHS:   # les variables déjà présentes (cloud) ne sont jamais écrasées
        if not os.path.exists(chemin):
            continue
        with open(chemin, encoding="utf-8") as fh:
            for raw in fh:
                line = raw.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                if line.startswith("export "):
                    line = line[7:]
                key, _, val = line.partition("=")
                if val.strip():
                    os.environ.setdefault(key.strip(), val.strip().strip('"').strip("'"))


def _headers():
    _load_env()
    key = os.environ.get("KIE_API_KEY")
    if not key:
        raise SystemExit("KIE_API_KEY absente du .env")
    return {"Authorization": f"Bearer {key}"}


def _check(resp):
    """kie.ai repond HTTP 200 meme en cas d'erreur : il faut lire `code`."""
    resp.raise_for_status()
    body = resp.json()
    if body.get("code") != 200:
        raise RuntimeError(f"kie.ai {body.get('code')}: {body.get('msg')}")
    return body["data"]


def credits():
    """Solde du compte (ne consomme rien)."""
    return _check(requests.get(BASE + "chat/credit", headers=_headers(), timeout=30))


def upload(path, upload_path="kit-email/refs"):
    """Envoie un fichier local, renvoie son URL (effacee par kie.ai sous 24 h)."""
    with open(path, "rb") as fh:
        resp = requests.post(
            UPLOAD_URL,
            headers=_headers(),
            files={"file": (os.path.basename(path), fh)},
            data={"uploadPath": upload_path},
            timeout=120,
        )
    return _check(resp)["downloadUrl"]


def task(task_id):
    return _check(requests.get(BASE + "jobs/recordInfo", params={"taskId": task_id},
                               headers=_headers(), timeout=30))


def generate(model, inp, timeout=600, poll=5):
    """Cree une tache et attend son resultat. Renvoie la fiche complete de la tache."""
    data = _check(requests.post(BASE + "jobs/createTask", headers=_headers(),
                                json={"model": model, "input": inp}, timeout=60))
    task_id = data["taskId"]
    t0 = time.time()
    while True:
        info = task(task_id)
        state = info.get("state")
        if state == "success":
            info["resultUrls"] = json.loads(info["resultJson"])["resultUrls"]
            return info
        if state == "fail":
            raise RuntimeError(f"tache {task_id} en echec : {info.get('failCode')} {info.get('failMsg')}")
        if time.time() - t0 > timeout:
            raise TimeoutError(f"tache {task_id} toujours '{state}' apres {timeout}s")
        time.sleep(poll)


if __name__ == "__main__":
    print("Solde :", credits(), "credits")
