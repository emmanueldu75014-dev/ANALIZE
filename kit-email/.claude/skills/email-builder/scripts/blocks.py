#!/usr/bin/env python3
"""Bibliothèque de blocs d'email. Rien de propre à une marque ici : tout vient de marque/brand.json.

Un email = une liste de rangées. Chaque fonction ci-dessous rend une ou plusieurs rangées <tr>.
`render(rows, preheader, mode)` assemble l'email :
  mode="klaviyo" : le HTML à pousser dans Klaviyo (balises {{ }} et {% %} intactes, images en chemins
                   locaux que push_klaviyo.py remplace par les URLs Klaviyo) ;
  mode="preview" : un fichier autonome pour le montrer (images intégrées, balises remplacées par un
                   exemple lisible).

Règles tenues par ces blocs (voir references/design-rules.md) : 600 px figé, le bouton au-dessus de
l'image du hero, jamais de texte sur une image, toutes les images cliquables, cartes d'une même rangée
de même hauteur, un seul pied pour tous les emails.
"""
import base64, json, mimetypes, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[4]        # la racine du projet (là où est CLAUDE.md)
import os
BRAND_DIR = ROOT / os.environ.get("MARQUE", "marque")      # dossier de la marque (MARQUE=autre-dossier pour une 2e boutique)
B = json.loads((BRAND_DIR / "brand.json").read_text())
C, F, L = B["colors"], B["fonts"], B["links"]
T = {"code": "CODE :", "your_code": "VOTRE CODE", "qty": "Quantité : ", "q_open": "«&nbsp;", "q_close": "&nbsp;»",
     "unsubscribe": "Se désinscrire", "emails_dir": "emails", **B.get("labels", {})}
W = 600


def a(url, inner, style=""):
    return f'<a href="{url}" target="_blank" style="text-decoration:none;{style}">{inner}</a>'


def img(src, url, alt="", w=W, style=""):
    return a(url, f'<img src="{src}" width="{w}" alt="{alt}" style="display:block;width:{w}px;max-width:100%;height:auto;border:0;{style}">')


def row(inner, bg=None, pad="0", align="center"):
    bg = bg or C["white"]
    return f'<tr><td align="{align}" bgcolor="{bg}" style="background:{bg};padding:{pad};">{inner}</td></tr>'


def button(label, url, dark=True, width=None):
    """Bouton rectangulaire, capitales espacées. dark=True : noir sur fond clair. False : blanc sur fond sombre."""
    bg, fg = (C["black"], C["white"]) if dark else (C["white"], C["black"])
    w = f"width:{width}px;" if width else ""
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>'
            f'<td align="center" bgcolor="{bg}" style="background:{bg};{w}">'
            + a(url, label.upper(), f'display:block;padding:17px 34px;font-family:{F["text"]};font-size:13px;'
                                    f'font-weight:bold;letter-spacing:2.2px;color:{fg};')
            + '</td></tr></table>')


def micro(text, color=None):
    return f'<div style="font-family:{F["text"]};font-size:13px;line-height:19px;color:{color or C["muted"]};padding-top:12px;">{text}</div>'


# ---------- le haut de l'email ----------
def bar(text, url=None):
    """Barre d'offre : une ligne, l'offre + l'échéance."""
    return row(a(url or L["home"], text, f'font-family:{F["text"]};font-size:12.5px;letter-spacing:.6px;color:{C["white"]};'),
               bg=C["black"], pad="11px 20px")


def hero(eyebrow, title, sub, cta, url, image, code=None, note=None, image_alt=""):
    """Bande sombre : logo, sur-titre, titre, phrase, (code), BOUTON, puis l'image juste dessous."""
    code_html = ""
    if code:
        code_html = (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:0 auto 22px;"><tr>'
                     f'<td style="border:1px dashed {C["accent"]};padding:11px 26px;font-family:{F["text"]};font-size:14px;'
                     f'letter-spacing:3px;color:{C["white"]};">{T["code"]} <b>{code}</b></td></tr></table>')
    top = (
        img(B["logo_white"], L["home"], B["name"], 190, "margin:0 auto;")
        + f'<div style="font-family:{F["text"]};font-size:12px;letter-spacing:3.4px;color:{C["accent"]};padding:30px 0 12px;">{eyebrow.upper()}</div>'
        + f'<div style="font-family:{F["title"]};font-size:40px;line-height:46px;color:{C["white"]};">{title}</div>'
        + (f'<div style="font-family:{F["text"]};font-size:16px;line-height:24px;color:#D9D6CF;padding:14px 0 0;">{sub}</div>' if sub else "")
        + '<div style="height:24px;line-height:24px;font-size:0;">&nbsp;</div>'
        + code_html + button(cta, url, dark=False)
        + (micro(note, "#A9A59C") if note else "")
    )
    return row(top, bg=C["dark"], pad="30px 44px 30px") + row(img(image, url, image_alt), bg=C["dark"])


# ---------- le corps ----------
def heading(title, sub=None, pad="44px 48px 6px"):
    h = f'<div style="font-family:{F["title"]};font-size:30px;line-height:36px;color:{C["text"]};">{title}</div>'
    if sub:
        h += f'<div style="font-family:{F["text"]};font-size:16px;line-height:25px;color:{C["text"]};padding-top:12px;">{sub}</div>'
    return row(h, pad=pad)


def text(html, pad="14px 56px", align="center", bg=None):
    return row(f'<div style="font-family:{F["text"]};font-size:16px;line-height:25px;color:{C["text"]};text-align:{align};">{html}</div>', pad=pad, bg=bg)


def cta(label, url, note=None, pad="22px 40px 40px", bg=None):
    """Le bouton qui revient après chaque section, avec sa micro-ligne."""
    return row(button(label, url) + (micro(note) if note else ""), pad=pad, bg=bg)


def rule():
    return row(f'<div style="height:1px;line-height:1px;font-size:0;background:{C["line"]};">&nbsp;</div>', pad="0 48px")


def _cart_card(image, title, qty, price, url, label):
    return (f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" '
            f'style="width:504px;border:1px solid {C["line"]};border-collapse:separate;margin:0 auto 14px;"><tr>'
            f'<td width="190" valign="middle" style="padding:16px;">' + a(url, f'<img src="{image}" width="190" alt="" style="display:block;width:190px;height:auto;border:0;">') + '</td>'
            f'<td valign="middle" align="left" style="padding:16px 20px 16px 6px;">'
            f'<div style="font-family:{F["title"]};font-size:21px;line-height:27px;color:{C["text"]};">{title}</div>'
            f'<div style="font-family:{F["text"]};font-size:14px;line-height:22px;color:{C["muted"]};padding:6px 0 14px;">{qty}{price}</div>'
            + f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{C["black"]}" style="background:{C["black"]};">'
            + a(url, label.upper(), f'display:block;padding:13px 20px;font-family:{F["text"]};font-size:11.5px;font-weight:bold;letter-spacing:1.8px;color:{C["white"]};')
            + '</td></tr></table></td></tr></table>')


# Balises Klaviyo de l'événement « Started Checkout » (Shopify). Image, nom, quantité et lien relevés sur un
# flow en service ; le prix est la balise standard de Klaviyo, à contrôler dans l'aperçu Klaviyo.
CART_URL = ("{{ organization.url|trim_slash }}/cart/{% for item in event.extra.line_items %}{{ item.variant_id }}:"
            "{{ item.quantity|floatformat:'0' }}{% if not forloop.last %},{% endif %}{% endfor %}?checkout%5Bemail%5D={{ email }}")
PREVIEW = {}   # balise -> texte d'exemple, rempli par les blocs dynamiques


def cart(title="Ce que vous aviez choisi", label="Finaliser ma commande", show_price=True, example=None):
    """LE bloc des emails d'abandon : les articles laissés, tirés de l'événement. Une carte par article."""
    ex = example or B["cart_example"]
    tag_img = ("{% if item.product.variant.images.0.src %}{{ item.product.variant.images.0.src }}"
               "{% else %}{{ item.product.images.0.src|missing_product_image }}{% endif %}")
    price = " &nbsp;·&nbsp; {% currency_format item.line_price|floatformat:2 %}" if show_price else ""
    card = _cart_card("@@CART_IMG@@", "{{ item.product.title }}", T["qty"] + "{{ item.quantity|floatformat:'0' }}", price, "@@CART_URL@@", label)
    live = "{% for item in event.extra.line_items %}" + card.replace("@@CART_IMG@@", tag_img).replace("@@CART_URL@@", CART_URL) + "{% endfor %}"
    mock = _cart_card(ex["image"], ex["title"], T["qty"] + "1", f' &nbsp;·&nbsp; {ex["price"]}' if show_price else "", ex["url"], label)
    PREVIEW[live] = mock
    return heading(title, pad="40px 48px 20px") + row(live, pad="0 48px 6px")


def viewed_product(title="Vous regardiez", label="Revoir cette pièce", example=None):
    """Navigation abandonnée : le produit vu (événement « Viewed Product »)."""
    ex = example or B["cart_example"]
    live = _cart_card("{{ event.ImageURL }}", "{{ event.Name }}", "", "{{ event.Price }}", "{{ event.URL }}", label)
    PREVIEW[live] = _cart_card(ex["image"], ex["title"], "", ex["price"], ex["url"], label)
    return heading(title, pad="40px 48px 20px") + row(live, pad="0 48px 6px")


def tiles(items, bg=None):
    """Réassurance : 4 tuiles sur une rangée (icône, titre, une ligne). Même hauteur : une seule rangée de cellules."""
    bg = bg or C["light"]
    n = len(items)
    cells = ""
    for i, (icon, t, s) in enumerate(items):
        border = f"border-left:1px solid {C['line']};" if i else ""
        cells += (f'<td width="{100 // n}%" valign="top" align="center" style="padding:6px 10px;{border}">'
                  f'<img src="assets/icons/{icon}.png" width="30" height="30" alt="" style="display:block;margin:0 auto 10px;width:30px;height:30px;">'
                  f'<div style="font-family:{F["title"]};font-size:17px;line-height:21px;color:{C["text"]};">{t}</div>'
                  f'<div style="font-family:{F["text"]};font-size:12.5px;line-height:18px;color:{C["muted"]};padding-top:5px;">{s}</div></td>')
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{cells}</tr></table>', bg=bg, pad="30px 22px")


def review(quote, name, product, image, url, side="right", stars=5):
    """Un avis : photo d'un côté, texte de l'autre. Alterner side d'un avis à l'autre."""
    star = f'<span style="color:{C["accent"]};font-size:18px;letter-spacing:3px;">' + "★" * stars + "</span>"
    txt = (f'<td valign="middle" align="left" bgcolor="{C["light"]}" style="background:{C["light"]};padding:26px 26px;">{star}'
           f'<div style="font-family:{F["title"]};font-size:18px;line-height:27px;font-style:italic;color:{C["text"]};padding:10px 0 12px;">{T["q_open"]}{quote}{T["q_close"]}</div>'
           f'<div style="font-family:{F["text"]};font-size:13px;line-height:19px;color:{C["muted"]};"><b style="color:{C["text"]};">{name}</b> · {product}</div></td>')
    pic = f'<td width="210" valign="middle" bgcolor="{C["light"]}" style="background:{C["light"]};">' + a(url, f'<img src="{image}" width="210" alt="" style="display:block;width:210px;height:auto;border:0;">') + '</td>'
    cells = txt + pic if side == "right" else pic + txt
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;"><tr>{cells}</tr></table>', pad="8px 48px 8px")


def products(items, label="Découvrir"):
    """Grille 2 colonnes : (image, nom, sous-ligne, url). Nombre pair d'articles."""
    out = ""
    for i in range(0, len(items), 2):
        cells = ""
        for j, (image, name, sub, url) in enumerate(items[i:i + 2]):
            cells += (f'<td width="244" valign="top" align="center" style="padding:0 0 26px;">'
                      + a(url, f'<img src="{image}" width="244" alt="{name}" style="display:block;width:244px;height:auto;border:0;">')
                      + f'<div style="font-family:{F["title"]};font-size:19px;line-height:24px;color:{C["text"]};padding:14px 6px 2px;">{name}</div>'
                      f'<div style="font-family:{F["text"]};font-size:13px;line-height:19px;color:{C["muted"]};padding-bottom:12px;">{sub}</div>'
                      f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr><td style="border:1px solid {C["black"]};">'
                      + a(url, label.upper(), f'display:block;padding:11px 22px;font-family:{F["text"]};font-size:11px;font-weight:bold;letter-spacing:1.8px;color:{C["black"]};')
                      + '</td></tr></table></td>')
            if j == 0:
                cells += '<td width="16" style="font-size:0;">&nbsp;</td>'
        out += f'<tr>{cells}</tr>'
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;">{out}</table>', pad="10px 48px 6px")


def coupon(offer, code, note, url):
    """Ticket d'une rangée : l'offre à gauche, le code à droite, séparés par un pointillé."""
    t = (f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;border:1px solid {C["accent"]};border-collapse:separate;"><tr>'
         f'<td width="52%" align="center" valign="middle" style="padding:22px 12px;font-family:{F["title"]};font-size:34px;line-height:38px;color:{C["text"]};">{offer}</td>'
         f'<td align="center" valign="middle" style="padding:22px 12px;border-left:1px dashed {C["accent"]};">'
         f'<div style="font-family:{F["text"]};font-size:11px;letter-spacing:2.6px;color:{C["muted"]};">{T["your_code"]}</div>'
         f'<div style="font-family:{F["text"]};font-size:22px;font-weight:bold;letter-spacing:3px;color:{C["text"]};padding-top:6px;">{code}</div></td></tr></table>')
    return row(a(url, t) + micro(note), pad="14px 48px 10px")


def compare(us, them, lines):
    """Tableau nous / les autres. lines = [(critère, nous, eux)]."""
    head = (f'<tr><td style="padding:12px 14px;"></td>'
            f'<td align="center" bgcolor="{C["dark"]}" style="background:{C["dark"]};padding:12px 10px;font-family:{F["title"]};font-size:17px;color:{C["white"]};">{us}</td>'
            f'<td align="center" style="padding:12px 10px;font-family:{F["title"]};font-size:17px;color:{C["muted"]};">{them}</td></tr>')
    body = ""
    for crit, a_, b_ in lines:
        body += (f'<tr><td style="padding:13px 14px;border-top:1px solid {C["line"]};font-family:{F["text"]};font-size:14px;line-height:20px;color:{C["text"]};">{crit}</td>'
                 f'<td align="center" bgcolor="{C["light"]}" style="background:{C["light"]};padding:13px 10px;border-top:1px solid {C["line"]};font-family:{F["text"]};font-size:14px;line-height:20px;color:{C["text"]};"><b>{a_}</b></td>'
                 f'<td align="center" style="padding:13px 10px;border-top:1px solid {C["line"]};font-family:{F["text"]};font-size:14px;line-height:20px;color:{C["muted"]};">{b_}</td></tr>')
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;">{head}{body}</table>', pad="12px 48px 12px")


def faq(items):
    """3 questions, les vraies objections. items = [(question, réponse)]."""
    out = ""
    for q, r in items:
        out += (f'<div style="font-family:{F["title"]};font-size:19px;line-height:25px;color:{C["text"]};padding:16px 0 5px;border-top:1px solid {C["line"]};">{q}</div>'
                f'<div style="font-family:{F["text"]};font-size:15px;line-height:23px;color:{C["text"]};padding-bottom:16px;">{r}</div>')
    return row(out, pad="8px 56px 8px", align="left")


def footer():
    """Le pied, identique dans tous les emails."""
    col = lambda title, links: (f'<td width="50%" valign="top" align="left" style="padding:0 10px;">'
                                f'<div style="font-family:{F["text"]};font-size:12px;font-weight:bold;letter-spacing:1.4px;color:{C["text"]};padding-bottom:8px;">{title.upper()}</div>'
                                + "".join(f'<div style="padding:3px 0;"><a href="{u}" target="_blank" style="font-family:{F["text"]};font-size:13px;color:{C["text"]};text-decoration:underline;">{t}</a></div>' for t, u in links)
                                + '</td>')
    cols = "".join(col(t, ls) for t, ls in B["footer_columns"])
    top = (img(B["logo_footer"], L["home"], B["name"], 150, "margin:0 auto;")
           + f'<table role="presentation" width="440" cellpadding="0" cellspacing="0" border="0" align="center" style="width:440px;margin-top:22px;"><tr>{cols}</tr></table>')
    social = a(L["instagram"], '<img src="assets/instagram.png" width="24" height="24" alt="Instagram" style="display:block;margin:0 auto 14px;width:24px;height:24px;border:0;">')
    note = f'<div style="font-family:{F["text"]};font-size:12px;line-height:18px;color:#BDBAB3;">{B["footer_note"]}</div>'
    unsub = (f'<div style="font-family:{F["text"]};font-size:12px;line-height:18px;color:{C["muted"]};">{B["unsubscribe_text"]} '
             '{% unsubscribe %}</div>')
    return row(top, bg=C["light"], pad="36px 40px 30px") + row(social + note, bg=C["dark"], pad="24px 40px 26px") + row(unsub, pad="16px 30px 22px")


# ---------- blocs : étapes, trio, sélecteur, texte brut ----------
def steps(items, url):
    """3 étapes numérotées, une photo par étape. items = [(image, titre, texte)]."""
    out = ""
    for i, (image, title, txt) in enumerate(items, 1):
        out += (f'<tr><td width="180" valign="middle" style="padding:0 0 22px;">' + a(url, f'<img src="{image}" width="180" alt="" style="display:block;width:180px;height:auto;border:0;">') + '</td>'
                f'<td valign="middle" align="left" style="padding:0 0 22px 24px;">'
                f'<div style="font-family:{F["title"]};font-size:30px;line-height:32px;color:{C["accent"]};">{i:02d}</div>'
                f'<div style="font-family:{F["title"]};font-size:21px;line-height:27px;color:{C["text"]};padding:4px 0 6px;">{title}</div>'
                f'<div style="font-family:{F["text"]};font-size:15px;line-height:23px;color:{C["text"]};">{txt}</div></td></tr>')
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;">{out}</table>', pad="14px 48px 4px")


def trio(items, bg=None):
    """Trio de faits : [(gros chiffre, légende)]. Une seule rangée de cellules."""
    bg = bg or C["light"]
    n = len(items)
    cells = ""
    for i, (big, small) in enumerate(items):
        border = f"border-left:1px solid {C['line']};" if i else ""
        cells += (f'<td width="{100 // n}%" valign="top" align="center" style="padding:4px 10px;{border}">'
                  f'<div style="font-family:{F["title"]};font-size:30px;line-height:36px;color:{C["text"]};">{big}</div>'
                  f'<div style="font-family:{F["text"]};font-size:13px;line-height:19px;color:{C["muted"]};padding-top:4px;">{small}</div></td>')
    return row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>{cells}</tr></table>', bg=bg, pad="30px 30px")


def selector(items):
    """Sélecteur d'usage : 3 tuiles cliquables [(image, titre, sous-ligne, url)], même hauteur."""
    cells = ""
    for i, (image, title, sub, url) in enumerate(items):
        if i:
            cells += '<td width="12" style="font-size:0;">&nbsp;</td>'
        cells += (f'<td width="160" valign="top" align="center" bgcolor="{C["light"]}" style="background:{C["light"]};">'
                  + a(url, f'<img src="{image}" width="160" alt="{title}" style="display:block;width:160px;height:auto;border:0;">')
                  + a(url, f'<div style="font-family:{F["title"]};font-size:18px;line-height:23px;color:{C["text"]};padding:14px 8px 2px;">{title}</div>'
                           f'<div style="font-family:{F["text"]};font-size:12.5px;line-height:18px;color:{C["muted"]};padding:0 8px 16px;">{sub}</div>')
                  + '</td>')
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;border-collapse:separate;"><tr>{cells}</tr></table>', pad="10px 48px 6px")


def _sig(signature, avatar, size=64):
    """Signature avec la photo ronde du fondateur (PNG détouré en rond, donc rond aussi dans Outlook)."""
    if not avatar:
        return signature
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td width="{size}" valign="middle" style="padding-right:14px;"><img src="{avatar}" width="{size}" height="{size}" alt="" '
            f'style="display:block;width:{size}px;height:{size}px;border:0;border-radius:50%;"></td>'
            f'<td valign="middle" align="left" style="font-family:{F["text"]};font-size:15px;line-height:22px;color:{C["text"]};">{signature}</td></tr></table>')


def plain(paragraphs, signature, link=None, ps=None, avatar=None):
    """Mot du fondateur : texte brut, pas de logo ni d'image, un lien souligné, signature, désinscription.
    paragraphs : liste de paragraphes HTML ; link=(texte, url) est inséré là où un paragraphe contient @@LIEN@@.
    ps : post-scriptum placé sous la signature (peut aussi contenir @@LIEN@@)."""
    def para(p, style):
        if link and "@@LIEN@@" in p:
            p = p.replace("@@LIEN@@", f'<a href="{link[1]}" target="_blank" style="color:{C["text"]};text-decoration:underline;">{link[0]}</a>')
        return f'<p style="{style}">{p}</p>'
    body = "".join(para(p, "margin:0 0 16px;") for p in paragraphs)
    body += f'<div style="margin:22px 0 0;">{_sig(signature, avatar)}</div>'
    if ps:
        body += para(ps, "margin:22px 0 0;")
    txt = f'<div style="font-family:{F["text"]};font-size:16px;line-height:25px;color:{C["text"]};text-align:left;">{body}</div>'
    unsub = (f'<div style="font-family:{F["text"]};font-size:12px;line-height:18px;color:{C["muted"]};text-align:left;padding-top:34px;">'
             f'{B["unsubscribe_text"]} ' + '{% unsubscribe %}</div>')
    return row(txt + unsub, pad="36px 40px 30px", align="left")


# ---------- blocs ajoutés ensuite : hero texte sur photo, catégories, split, fondateur, valeur ----------
def _bg_cell(image, w, h, inner, valign="middle", pad="0"):
    """Cellule à image de fond, texte posé dessus (pas de dégradé). VML pour Outlook bureau."""
    return (f'<td background="{image}" bgcolor="{C["dark"]}" width="{w}" height="{h}" valign="{valign}" '
            f'style="background:{C["dark"]} url({image}) center center / cover no-repeat;background-image:url({image});'
            f'background-size:cover;background-position:center;width:{w}px;height:{h}px;padding:{pad};">'
            f'<!--[if gte mso 9]><v:rect xmlns:v="urn:schemas-microsoft-com:vml" fill="true" stroke="false" style="width:{w}px;height:{h}px;">'
            f'<v:fill type="frame" src="{image}" color="{C["dark"]}" /><v:textbox inset="0,0,0,0"><![endif]-->'
            f'{inner}<!--[if gte mso 9]></v:textbox></v:rect><![endif]--></td>')


SHADOW = "text-shadow:0 1px 14px rgba(0,0,0,.55);"


def hero_overlay(eyebrow, title, sub, cta, url, image, code=None, note=None, height=640, logo=True):
    """Hero sans dégradé : le titre, le code et le bouton posés directement sur la photo (image déjà assombrie
    uniformément par images.overlay_image). Logo sur une fine bande sombre au-dessus."""
    code_html = ""
    if code:
        code_html = (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" style="margin:0 auto 22px;"><tr>'
                     f'<td style="border:1px dashed {C["accent"]};padding:11px 26px;font-family:{F["text"]};font-size:14px;'
                     f'letter-spacing:3px;color:{C["white"]};background:rgba(0,0,0,.35);">{T["code"]} <b>{code}</b></td></tr></table>')
    inner = (f'<div style="padding:0 44px;text-align:center;">'
             f'<div style="font-family:{F["text"]};font-size:12px;letter-spacing:3.4px;color:{C["accent"]};padding-bottom:14px;{SHADOW}">{eyebrow.upper()}</div>'
             f'<div style="font-family:{F["title"]};font-size:44px;line-height:50px;color:{C["white"]};{SHADOW}">{title}</div>'
             + (f'<div style="font-family:{F["text"]};font-size:17px;line-height:25px;color:{C["white"]};padding:16px 0 0;{SHADOW}">{sub}</div>' if sub else "")
             + '<div style="height:26px;line-height:26px;font-size:0;">&nbsp;</div>'
             + code_html + button(cta, url, dark=False)
             + (micro(note, "#E8E5DE").replace("padding-top:12px;", f"padding-top:12px;{SHADOW}") if note else "")
             + '</div>')
    top = row(img(B["logo_white"], L["home"], B["name"], 170, "margin:0 auto;"), bg=C["dark"], pad="22px 40px 20px") if logo else ""
    return top + f'<tr>{_bg_cell(image, W, height, inner)}</tr>'


def categories(items, title=None, sub=None):
    """Tuiles catégories 2 × 2, le nom posé sur la photo. items = [(image carrée assombrie, nom, sous-ligne, url)]."""
    out = ""
    for i in range(0, len(items), 2):
        cells = ""
        for j, (image, name, small, url) in enumerate(items[i:i + 2]):
            inner = a(url, f'<div style="font-family:{F["title"]};font-size:24px;line-height:28px;color:{C["white"]};{SHADOW}">{name}</div>'
                           f'<div style="font-family:{F["text"]};font-size:11px;letter-spacing:2px;color:{C["white"]};padding-top:8px;{SHADOW}">{small.upper()}</div>'
                           f'<div style="width:34px;height:1px;background:{C["accent"]};margin:10px auto 0;font-size:0;line-height:1px;">&nbsp;</div>')
            cells += _bg_cell(image, 244, 244, f'<div style="text-align:center;padding:0 10px 26px;">{inner}</div>', valign="bottom")
            if j == 0:
                cells += '<td width="16" style="font-size:0;">&nbsp;</td>'
        out += f'<tr>{cells}</tr><tr><td colspan="3" height="16" style="font-size:0;line-height:16px;">&nbsp;</td></tr>'
    head = heading(title, sub, pad="42px 48px 22px") if title else ""
    return head + row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;">{out}</table>', pad="0 48px 10px")


def split(image, eyebrow, title, txt, link_label, url, side="left", bg=None):
    """Image d'un côté, texte de l'autre (alterner side). Le lien est un vrai texte souligné."""
    bg = bg or C["white"]
    pic = f'<td width="252" valign="middle">' + a(url, f'<img src="{image}" width="252" alt="" style="display:block;width:252px;height:auto;border:0;">') + '</td>'
    txt_td = (f'<td valign="middle" align="left" style="padding:0 0 0 26px;">' if side == "left" else f'<td valign="middle" align="left" style="padding:0 26px 0 0;">')
    txt_td += (f'<div style="font-family:{F["text"]};font-size:11px;letter-spacing:2.6px;color:{C["accent"]};padding-bottom:8px;">{eyebrow.upper()}</div>'
               f'<div style="font-family:{F["title"]};font-size:24px;line-height:30px;color:{C["text"]};padding-bottom:10px;">{title}</div>'
               f'<div style="font-family:{F["text"]};font-size:15px;line-height:23px;color:{C["text"]};padding-bottom:14px;">{txt}</div>'
               + a(url, link_label.upper(), f'font-family:{F["text"]};font-size:12px;font-weight:bold;letter-spacing:1.8px;color:{C["black"]};border-bottom:1px solid {C["black"]};padding-bottom:2px;')
               + '</td>')
    cells = pic + txt_td if side == "left" else txt_td + pic
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;"><tr>{cells}</tr></table>', bg=bg, pad="26px 48px")


def founder_box(paragraphs, signature, eyebrow="Le mot du fondateur", avatar=None):
    """Mot du fondateur encadré, dans un email visuel : serif, filet doré, signature."""
    body = "".join(f'<p style="margin:0 0 14px;">{p}</p>' for p in paragraphs)
    inner = (f'<div style="font-family:{F["text"]};font-size:11px;letter-spacing:2.6px;color:{C["accent"]};padding-bottom:14px;">{eyebrow.upper()}</div>'
             f'<div style="font-family:{F["title"]};font-size:18px;line-height:28px;color:{C["text"]};">{body}</div>'
             f'<div style="width:40px;height:1px;background:{C["accent"]};margin:6px 0 12px;font-size:0;line-height:1px;">&nbsp;</div>'
             f'<div style="font-family:{F["text"]};font-size:14px;line-height:21px;color:{C["text"]};">{_sig(signature, avatar, 56)}</div>')
    return row(f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;border-left:2px solid {C["accent"]};"><tr>'
               f'<td align="left" style="padding:6px 0 6px 26px;">{inner}</td></tr></table>', bg=C["light"], pad="40px 48px")


def value_stack(title, items, footnote=None, bg=None, total=None):
    """Ce qui vient avec chaque commande : [(élément, détail, valeur)] — la valeur affichée à part (Hormozi)."""
    bg = bg or C["white"]
    rows_ = ""
    for name, detail, value in items:
        rows_ += (f'<tr><td width="28" valign="top" style="padding:14px 0;border-top:1px solid {C["line"]};font-family:{F["text"]};font-size:16px;color:{C["accent"]};">&#10003;</td>'
                  f'<td valign="top" align="left" style="padding:14px 10px 14px 0;border-top:1px solid {C["line"]};">'
                  f'<div style="font-family:{F["title"]};font-size:18px;line-height:24px;color:{C["text"]};">{name}</div>'
                  f'<div style="font-family:{F["text"]};font-size:13.5px;line-height:20px;color:{C["muted"]};padding-top:3px;">{detail}</div></td>'
                  f'<td width="110" valign="top" align="right" style="padding:14px 0;border-top:1px solid {C["line"]};font-family:{F["text"]};font-size:12px;font-weight:bold;letter-spacing:1.4px;color:{C["text"]};">{value.upper()}</td></tr>')
    if total:                                  # la ligne qui additionne tout, avant le prix (Hormozi)
        lab, val = total
        rows_ += (f'<tr><td colspan="2" align="left" bgcolor="{C["dark"]}" style="background:{C["dark"]};padding:16px 16px;'
                  f'font-family:{F["title"]};font-size:19px;line-height:24px;color:{C["white"]};">{lab}</td>'
                  f'<td align="right" bgcolor="{C["dark"]}" style="background:{C["dark"]};padding:16px 16px;font-family:{F["text"]};'
                  f'font-size:12px;font-weight:bold;letter-spacing:1.4px;color:{C["accent"]};">{val.upper()}</td></tr>')
    t = f'<table role="presentation" width="504" cellpadding="0" cellspacing="0" border="0" align="center" style="width:504px;">{rows_}</table>'
    return heading(title, pad="42px 48px 16px") + row(t + (micro(footnote) if footnote else ""), bg=bg, pad="0 48px 14px")


# ---------- assemblage ----------
def render(rows, preheader, mode="klaviyo", title="", bg=None):
    body = "".join(rows)
    bg = bg or C["light"]
    html = (f'<!DOCTYPE html><html lang="{B["lang"]}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width={W}"><title>{title}</title></head>'
            f'<body style="margin:0;padding:0;background:{bg};">'
            f'<div style="display:none;max-height:0;overflow:hidden;font-size:1px;line-height:1px;color:{bg};">{preheader}</div>'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{bg}" style="background:{bg};min-width:{W}px;"><tr><td align="center">'
            f'<table role="presentation" width="{W}" cellpadding="0" cellspacing="0" border="0" style="width:{W}px;min-width:{W}px;background:{C["white"]};">{body}</table>'
            '</td></tr></table></body></html>')
    if mode == "klaviyo":
        return html
    for live, mock in PREVIEW.items():                       # les blocs dynamiques deviennent un exemple lisible
        html = html.replace(live, mock)
    html = html.replace("{% unsubscribe %}", f'<a href="#" style="color:inherit;">{T["unsubscribe"]}</a>')
    html = re.sub(r"\{% if first_name %\}(.*?)\{% endif %\}", r"\1", html, flags=re.S)
    html = re.sub(r"\{\{\s*first_name[^}]*\}\}", B.get("preview_first_name", "Camille"), html)
    html = html.replace(CART_URL, B["cart_example"]["url"])
    html = html.replace("{{ event.URL }}", B["cart_example"]["url"])
    left = re.findall(r"\{[{%].*?[}%]\}", html)
    if left:
        raise SystemExit(f"balises non remplacées dans l'aperçu : {sorted(set(left))[:5]}")

    def embed(m):
        p = BRAND_DIR / m.group(1)
        if not p.exists():
            raise SystemExit(f"image introuvable : {p}")
        mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
        return f'src="data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"'
    html = re.sub(r'src="((?:assets|photos|visuels)/[^"]+)"', embed, html)
    html = re.sub(r'background="((?:assets|photos|visuels)/[^"]+)"', lambda m: "background=" + embed(m)[4:], html)
    return re.sub(r"url\(((?:assets|photos|visuels)/[^)]+)\)", lambda m: "url(" + embed(m)[5:-1] + ")", html)


def write(folder, name, rows, preheader, subject, bg=None):
    """Écrit <name>.html (pour Klaviyo), <name>.preview.html (à montrer) et une fiche objet / aperçu."""
    out = ROOT / T["emails_dir"] / folder
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{name}.html").write_text(render(rows, preheader, "klaviyo", subject, bg))
    (out / f"{name}.preview.html").write_text(render(rows, preheader, "preview", subject, bg))
    meta = out / "objets.json"
    d = json.loads(meta.read_text()) if meta.exists() else {}
    d[name] = {"objet": subject, "apercu": preheader}
    meta.write_text(json.dumps(d, indent=1, ensure_ascii=False))
    print("écrit", out / f"{name}.html", "+ preview")
