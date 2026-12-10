#!/usr/bin/env python3
"""Fabrique les icônes PNG (Lucide) à la couleur de la marque : marque/assets/icons/<nom>.svg -> <nom>.png.

    python3 .claude/skills/email-builder/scripts/icons.py            # toutes, couleur "text" de brand.json
    python3 .claude/skills/email-builder/scripts/icons.py "#C8A24A"  # une autre couleur

Pour ajouter une icône : télécharger son SVG depuis lucide.dev dans marque/assets/icons/, relancer.
Demande Google Chrome (rendu sans fenêtre, fond transparent).
"""
import json, pathlib, subprocess, sys, tempfile
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[4]
ICONS = ROOT / "marque/assets/icons"
def find_chrome():
    """Chrome ou Edge, sur Mac, Windows ou Linux."""
    import os, shutil
    for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"]:
        if os.path.exists(c):
            return c
    for name in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge"):
        if shutil.which(name):
            return shutil.which(name)
    raise SystemExit("Google Chrome (ou Edge) introuvable : l'installer, il sert à capturer les emails.")


CHROME = find_chrome()
color = sys.argv[1] if len(sys.argv) > 1 else json.loads((ROOT / "marque/brand.json").read_text())["colors"]["text"]
tmp = pathlib.Path(tempfile.mkdtemp())
for svg in sorted(ICONS.glob("*.svg")):
    s = svg.read_text().replace('stroke="currentColor"', f'stroke="{color}"').replace('stroke-width="2"', 'stroke-width="1.5"')
    page = tmp / f"{svg.stem}.html"
    s = s.replace('width="24"', 'width="120"').replace('height="24"', 'height="120"')
    page.write_text('<html><body style="margin:0;background:transparent;">' + s + '</body></html>')
    shot = tmp / f"{svg.stem}.png"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                    "--window-size=120,120", f"--screenshot={shot}", f"file://{page}"], check=True, capture_output=True)
    Image.open(shot).convert("RGBA").save(ICONS / f"{svg.stem}.png")
    print("icône", svg.stem)
