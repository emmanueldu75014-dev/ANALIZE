#!/usr/bin/env python3
"""Pousse les emails d'un dossier dans Klaviyo, EN BROUILLON : images dans la bibliothèque, puis templates.

    python3 .claude/skills/email-builder/scripts/push_klaviyo.py check   abandon-commande   # ne touche à rien
    python3 .claude/skills/email-builder/scripts/push_klaviyo.py images  abandon-commande
    python3 .claude/skills/email-builder/scripts/push_klaviyo.py templates abandon-commande

Ce script ne sait PAS envoyer : il ne crée ni flow, ni campagne, ni programmation. Un template ne part
vers personne tant qu'il n'est pas rattaché à un flow ou une campagne (voir references/klaviyo.md), ce qui
demande un accord à part. Relançable sans doublon : l'état est gardé dans emails/<dossier>/klaviyo_state.json.
Clé : KLAVIYO_PRIVATE_KEY dans .env (à la racine du projet).
"""
import json, pathlib, re, ssl, sys, time, urllib.error, urllib.request, uuid
try:                                   # le Python de python.org n'a pas les certificats du système
    import certifi
    SSL = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    SSL = ssl.create_default_context()

ROOT = pathlib.Path(__file__).resolve().parents[4]
BRAND = ROOT / "marque"
REV = "2026-07-15"
IMG = r'(?:src|background)="((?:assets|photos|visuels)/[^"]+)"|url\(((?:assets|photos|visuels)/[^)]+)\)'


def found(html):
    """Chemins d'images locales : <img src>, fonds (background=, url()) et images Outlook (VML)."""
    return sorted({a or b for a, b in re.findall(IMG, html)}, key=len, reverse=True)


def key():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("KLAVIYO_PRIVATE_KEY=") and line.split("=", 1)[1].strip():
                return line.split("=", 1)[1].strip()
    raise SystemExit("KLAVIYO_PRIVATE_KEY manquante : copier .env.example en .env et la remplir.")


def api(method, path, body=None, raw=None, ctype="application/vnd.api+json"):
    for attempt in range(5):
        req = urllib.request.Request("https://a.klaviyo.com/api/" + path, method=method,
                                     data=raw if raw is not None else (json.dumps(body).encode() if body is not None else None))
        req.add_header("Authorization", f"Klaviyo-API-Key {key()}")
        req.add_header("revision", REV)
        req.add_header("accept", "application/vnd.api+json")
        if body is not None or raw is not None:
            req.add_header("content-type", ctype)
        try:
            with urllib.request.urlopen(req, timeout=60, context=SSL) as r:
                return json.loads(r.read() or b"{}")
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 4:
                time.sleep(3 * (attempt + 1)); continue
            raise SystemExit(f"Klaviyo {method} {path} -> {e.code}: {e.read().decode()[:800]}")


def load(folder):
    d = ROOT / "emails" / folder
    if not d.is_dir():
        raise SystemExit(f"dossier introuvable : {d}")
    state_f = d / "klaviyo_state.json"
    state = json.loads(state_f.read_text()) if state_f.exists() else {"images": {}, "templates": {}}
    emails = sorted(p for p in d.glob("*.html") if not p.name.endswith(".preview.html"))
    return d, state_f, state, emails


def check(folder):
    d, _, state, emails = load(folder)
    ok = True
    for p in emails:
        h = p.read_text()
        imgs = found(h)
        missing = [i for i in imgs if not (BRAND / i).exists()]
        bal = {t: (h.count("{% " + t), h.count("{% end" + t)) for t in ("for", "if", "with")}
        bad = {t: v for t, v in bal.items() if v[0] != v[1]}
        en = "/en/" in h
        unsub = "{% unsubscribe" in h
        print(f"{p.name}: {len(imgs)} images, {len(missing)} manquantes, balises {'OK' if not bad else bad}, "
              f"désinscription {'OK' if unsub else 'ABSENTE'}, liens /en/ {'OUI' if en else 'non'}")
        ok = ok and not missing and not bad and unsub and not en
    print("prêt à pousser" if ok else "à corriger avant de pousser")
    return ok


def images(folder):
    d, state_f, state, emails = load(folder)
    need = sorted({m for p in emails for m in found(p.read_text())})
    for rel in need:
        if rel in state["images"]:
            continue
        path = BRAND / rel
        boundary = uuid.uuid4().hex
        mime = "image/png" if rel.endswith(".png") else "image/jpeg"
        name = f"{folder}-{path.name}"
        body = (f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{name}"\r\nContent-Type: {mime}\r\n\r\n').encode() \
            + path.read_bytes() + (f'\r\n--{boundary}\r\nContent-Disposition: form-data; name="name"\r\n\r\n{name}\r\n--{boundary}--\r\n').encode()
        r = api("POST", "image-upload/", raw=body, ctype=f"multipart/form-data; boundary={boundary}")
        state["images"][rel] = r["data"]["attributes"]["image_url"]
        state_f.write_text(json.dumps(state, indent=1, ensure_ascii=False))
        print("  image", rel, "->", state["images"][rel])
    print(len(need), "images référencées")


def templates(folder):
    if not check(folder):
        raise SystemExit("arrêt : corriger d'abord.")
    d, state_f, state, emails = load(folder)
    for p in emails:
        html = p.read_text()
        for rel in found(html):
            if rel in state["images"]:
                html = html.replace(rel, state["images"][rel])
        left = found(html)
        if left:
            raise SystemExit(f"{p.name}: images pas encore envoyées {left[:3]} -> lancer d'abord « images {folder} »")
        name = f"[BROUILLON kit] {folder} — {p.stem}"
        if p.stem in state["templates"]:
            tid = state["templates"][p.stem]
            api("PATCH", f"templates/{tid}/", {"data": {"type": "template", "id": tid, "attributes": {"html": html}}})
            print("  template mis à jour", p.stem, tid)
        else:
            r = api("POST", "templates/", {"data": {"type": "template", "attributes": {"name": name, "editor_type": "CODE", "html": html}}})
            state["templates"][p.stem] = r["data"]["id"]
            state_f.write_text(json.dumps(state, indent=1, ensure_ascii=False))
            print("  template créé", p.stem, "->", r["data"]["id"], "|", name)
    print("Rien n'est envoyé. Dans Klaviyo : Contenu > Templates, ouvrir, Aperçu, Envoyer un test.")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("check", "images", "templates"):
        raise SystemExit(__doc__)
    {"check": check, "images": images, "templates": templates}[sys.argv[1]](sys.argv[2])
