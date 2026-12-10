#!/usr/bin/env python3
"""Capture un aperçu d'email en PNG pour le relire (ordinateur 600 px, et téléphone 375 px).

    python3 .claude/skills/email-builder/scripts/render.py emails/abandon-commande/E1-visuel.preview.html

Écrit à côté : <nom>.png (l'email entier) et <nom>.mobile.png (le premier écran d'un téléphone).
Toujours refaire la capture après avoir régénéré l'email : une vieille capture ment.
"""
import pathlib, subprocess, sys
from PIL import Image, ImageChops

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
src = pathlib.Path(sys.argv[1]).resolve()
base = src.with_suffix("").with_suffix("")          # retire .preview.html
shot = base.with_suffix(".png")
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
                "--window-size=600,9000", "--virtual-time-budget=8000", f"--screenshot={shot}", f"file://{src}"],
               check=True, capture_output=True)
im = Image.open(shot).convert("RGB")
bg = Image.new("RGB", im.size, im.getpixel((im.width - 1, im.height - 1)))
box = ImageChops.difference(im, bg).getbbox()
im = im.crop((0, 0, im.width, min(im.height, box[3] + 30)))
im.save(shot)
# premier écran d'un téléphone : 375 x 667 points = les 1067 premiers px de l'email à 600 px de large
fold = im.crop((0, 0, im.width, min(im.height, round(667 * 600 / 375) * 2))).resize((375 * 2, 667 * 2), Image.LANCZOS)
fold.save(base.with_suffix(".mobile.png"))
print(shot, im.size, "| premier écran mobile :", base.with_suffix(".mobile.png"))
