#!/usr/bin/env python3
"""Email d'exemple (bienvenue, email 1) : montre les blocs du kit avec une photo de démonstration.
À lancer une fois marque/brand.json créé :

    python3 emails/exemple-bienvenue/build.py
    python3 .claude/skills/email-builder/scripts/render.py emails/exemple-bienvenue/E1-visuel.preview.html
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / ".claude/skills/email-builder/scripts"))
import blocks as K                                   # noqa: E402
from images import hero_image, overlay_image, square  # noqa: E402

L = K.L
CODE = "BIENVENUE10"
URL = f'{L["home"].rstrip("/")}/discount/{CODE}?redirect=%2Fcollections%2Fall'
PHOTO = "photos/demo-produit.jpg"

K.write("exemple-bienvenue", "E1-visuel", [
    K.bar(f"Bienvenue &nbsp;·&nbsp; −10 % avec {CODE} &nbsp;·&nbsp; Valable 7 jours", URL),
    K.hero_overlay(eyebrow="Bienvenue chez nous", title="Le résultat que votre client<br>attend, en une phrase.",
                   sub="Une phrase qui dit ce qu'il obtient.<br>−10 % sur votre première commande.", code=CODE,
                   cta="Utiliser mon code", url=URL, image=overlay_image(PHOTO, "visuels/demo-hero.jpg")),
    K.categories([(overlay_image(PHOTO, f"visuels/demo-cat{i}.jpg", ratio=1.0, dim=0.3, width=488), nom, sous, URL)
                  for i, (nom, sous) in enumerate([("Catégorie 1", "Ce qu'elle apporte"), ("Catégorie 2", "Ce qu'elle apporte"),
                                                    ("Catégorie 3", "Ce qu'elle apporte"), ("Meilleures ventes", "Les préférées")])],
                 title="Par où commencer", sub="Les catégories de la boutique, une tuile chacune."),
    K.cta("Utiliser mon code", URL, pad="14px 40px 36px"),
    K.value_stack("Ce qui vient avec chaque commande", [
        ("Le packaging", "Ce qu'il y a dans le colis, relu sur le site.", "Inclus"),
        ("La garantie", "Sa durée exacte, relue sur la page garantie.", "Incluse"),
        ("Les retours", "Le délai exact, relu sur la page retours.", "Inclus"),
        ("La livraison", "Le délai et le prix exacts.", "Offerte"),
    ], total=("Tout cela, avec votre commande", "Inclus"),
       footnote="Une question avant de commander ? Répondez à cet e-mail."),
    K.founder_box(["Deux ou trois phrases vraies du fondateur : pourquoi la marque existe, ce qu'il refuse de vendre."],
                  "<b>Prénom</b><br>Fondateur", eyebrow="Le mot du fondateur"),
    K.cta("Utiliser mon code", URL, note="Valable 7 jours.", pad="26px 40px 40px"),
    K.footer(),
], preheader="Et tout ce qui arrive avec chaque commande.", subject="Bienvenue. Voici −10 %")
