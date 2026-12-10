---
name: email-builder
description: Construit en interne les emails Klaviyo de la marque, du brief au brouillon prêt à relire — flows (welcome, commande entamée, panier, navigation abandonnée, après achat, avis, cross-sell, winback), campagnes, et lancements avec liste VIP (Black Friday, Nouvel An). Copy, HTML à la charte, visuels, bloc produit dynamique, segments d'actifs, push en brouillon dans Klaviyo. À utiliser dès qu'on parle d'email, de flow, de campagne, de newsletter, de Klaviyo, de lancement, de liste VIP, de Black Friday, de délivrabilité ou de calendrier d'envois.
---

# Email builder — du brief au brouillon dans Klaviyo

Si `marque/MARQUE.md` contient encore des `<À REMPLIR>` : faire d'abord l'onboarding décrit dans
`CLAUDE.md` (section « Première session »). Aucun email avant.

Lisez dans cet ordre, selon la demande :

1. `marque/MARQUE.md` et `marque/brand.json` (à la racine du projet) — toujours.
2. `references/process.md` — les étapes et les validations entre chacune.
3. `references/design-patterns.md` — quoi mettre et dans quel ordre : le premier écran, un rôle par
   email, la bibliothèque de blocs, le bloc produit dynamique, les images. **Avant toute maquette.**
4. `references/design-rules.md` — les règles de finition. **Avant tout rendu.**
5. `references/copy.md` — le copy : écrit en français, pas traduit ; les calques à bannir ; les boutons.
   **Avant d'écrire une ligne.**
6. `references/offre-irresistible.md` — présenter l'offre pour que la valeur passe avant le prix.
   **Avant d'écrire un email qui vend** (welcome, abandons, lancements).
7. `references/flows.md` — le plan de chaque flow (délais, rôle de chaque email, objets, blocs).
8. `references/delivrabilite.md` — segments d'actifs, exclusions, seuils. **Avant toute campagne.**
9. `references/lancement-vip.md` — un lancement avec liste VIP et coupons limités, jour par jour.
   Pour le Black Friday : `references/offre-black-friday.md` (l'offre se règle avec le fondateur,
   question par question, avant toute construction).
10. `references/calendrier-fin-annee.md` — d'octobre à mi-janvier.
11. `references/klaviyo.md` — les appels qui marchent et les pièges.
12. `references/visuels.md` — choisir, recadrer, générer une image.

## Scripts

- `scripts/blocks.py` — la bibliothèque de blocs (barre d'offre, hero, hero sur photo, bloc produit
  dynamique, coupon, grille produits, catégories, réassurance, avis, tableau comparatif, FAQ, ce qui vient
  avec la commande, mot du fondateur, pied). Lit `marque/brand.json`.
- `scripts/images.py` — recadrage et fondu des images.
- `scripts/icons.py` — icônes à la couleur de la marque.
- `scripts/render.py` — capture PNG de l'email entier et du premier écran mobile.
- `scripts/push_klaviyo.py` — images et templates vers Klaviyo, **en brouillon**. N'envoie rien.
- `outils/shopify_gql.py` — lecture de la boutique Shopify. `outils/segments.py` — les segments d'actifs.

Un email se construit comme `emails/<flow>/build.py` : une liste de blocs, puis `K.write(...)`. Le premier
email construit sert ensuite de modèle aux suivants.

## Les règles qui ne se discutent pas

- **Rien dans Klaviyo sans accord écrit pour l'action précise.** Brouillons après un premier oui,
  activation ou envoi après un second.
- **Le premier écran** : barre d'offre → logo → sur-titre → titre → une phrase → code → **bouton** →
  image. Le bouton est au-dessus de l'image.
- **Tout email d'abandon porte le bloc produit dynamique**, juste sous le hero.
- **Le copy est écrit en français, pas traduit** : relu à voix haute, aucun calque de l'anglais.
- **Valider tout le contenu avant d'activer** : un flow en ligne ne se corrige plus par l'API.
- **Jamais toute la base** : une campagne part vers un segment d'actifs, avec ses exclusions.
- **Montrer chaque rendu** (email entier + premier écran mobile) avant de dire que c'est prêt.
