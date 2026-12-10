#!/usr/bin/env python3
"""Prépare les images d'un email : recadrage à la bonne proportion et fondu dans le fond de l'email.

    from images import hero_image, square
    hero_image("photos/04_....jpg", "visuels/hero-abandon.jpg", ratio=0.66, center=(0.5, 0.55))
    square("photos/14_....jpg", "visuels/avis-1.jpg", center=(0.5, 0.5), zoom=1.15)

ratio = hauteur / largeur de l'image finale. center = le point du produit à garder au milieu (0 à 1).
Un recadrage ne sort jamais de la photo (sinon un bord noir apparaît). Sorties en JPEG ~1200 px.
"""
import json, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[4]
import os
BRAND = ROOT / os.environ.get("MARQUE", "marque")
DARK = json.loads((BRAND / "brand.json").read_text())["colors"]["dark"]


def _crop(im, ratio, center, zoom=1.0):
    w = im.width / zoom
    h = w * ratio
    if h > im.height:
        h = im.height; w = h / ratio
    x = min(max(center[0] * im.width - w / 2, 0), im.width - w)
    y = min(max(center[1] * im.height - h / 2, 0), im.height - h)
    return im.crop((round(x), round(y), round(x + w), round(y + h)))


def hero_image(src, out, ratio=0.66, center=(0.5, 0.5), zoom=1.0, fade=0.28, color=DARK, width=1200):
    """Image du hero : le haut se fond dans la bande sombre du dessus (aucun raccord visible)."""
    im = _crop(Image.open(BRAND / src).convert("RGB"), ratio, center, zoom)
    im = im.resize((width, round(width * ratio)), Image.LANCZOS)
    band = Image.new("RGB", im.size, color)
    mask = Image.new("L", im.size, 0)
    n = round(im.height * fade)
    px = mask.load()
    for y in range(n):
        v = round(255 * (1 - y / n) ** 1.6)          # progressif, pas de palier
        for x in range(im.width):
            px[x, y] = v
    im = Image.composite(band, im, mask)
    (BRAND / out).parent.mkdir(parents=True, exist_ok=True)
    im.save(BRAND / out, quality=88)
    return out


def square(src, out, center=(0.5, 0.5), zoom=1.0, width=600):
    im = _crop(Image.open(BRAND / src).convert("RGB"), 1.0, center, zoom).resize((width, width), Image.LANCZOS)
    (BRAND / out).parent.mkdir(parents=True, exist_ok=True)
    im.save(BRAND / out, quality=88)
    return out


def overlay_image(src, out, ratio=1.05, center=(0.5, 0.5), zoom=1.0, dim=0.38, width=1200):
    """Image pour un texte posé dessus : assombrie uniformément (pas de dégradé) pour que le blanc se lise."""
    im = _crop(Image.open(BRAND / src).convert("RGB"), ratio, center, zoom).resize((width, round(width * ratio)), Image.LANCZOS)
    im = Image.blend(im, Image.new("RGB", im.size, (0, 0, 0)), dim)
    (BRAND / out).parent.mkdir(parents=True, exist_ok=True)
    im.save(BRAND / out, quality=86)
    return out
