# Le plan des flows

Un flow = une suite d'emails déclenchée par un geste du client. Chaque email a **un rôle**. L'offre monte
doucement d'un email à l'autre et son échéance descend. On alterne visuel et mot du fondateur en texte.
Les niveaux de remise sont ceux que la marque pratique déjà (`MARQUE.md`) : c'est le fondateur qui les
fixe, on ne les monte pas de soi-même. Les codes cités ici (BIENVENUE10, PANIER10) sont des exemples.

Sortie de tous les flows : la personne a commandé. Ne jamais laisser deux flows actifs sur le même
déclencheur.

Les quatre flows qui rapportent le plus (welcome, commande entamée, panier, navigation) suivent
`offre-irresistible.md` : la valeur avant le prix, le bloc « ce qui vient avec chaque commande ». Leurs
images du haut montrent un humain quand c'est possible, et chaque email pousse plusieurs catégories.

## 1. Commande entamée (priorité 1) — déclencheur « Started Checkout »

| # | Délai | Format | Rôle | Objet (exemple) | Blocs |
|---|---|---|---|---|---|
| 1 | 1 h | visuel | Rappeler, sans remise | Votre sélection n'attend plus que vous | hero + bouton → **panier dynamique** → une ligne d'aide → ce qui vient avec la commande → réassurance → 1 avis |
| 2 | 24 h | visuel | Lever les doutes + la remise | Une attention pour finaliser votre commande | hero avec le code → **panier dynamique** → FAQ (3 objections réelles du service client) → section packaging → coupon |
| 3 | 48 h | visuel | Dernières heures | Dernières heures pour votre code | hero court → **panier dynamique** → coupon → 2 avis |
| 4 | 72 h | texte fondateur | Le mot personnel | Je voulais vous écrire moi-même | 6 à 8 lignes, pourquoi cette marque, « répondez-moi », un lien vers le panier, photo ronde en signature |

Le premier email construit (le n° 1) sert de modèle à tous les autres : `emails/abandon-commande/build.py`.

## 2. Panier abandonné — déclencheur « Added to Cart » (sans commande entamée)

Trois emails : 2 h (rappel, **produit dynamique**), 24 h (preuve : avis + tableau nous / les autres),
72 h (remise courte, par exemple PANIER10). Exclure les personnes déjà dans le flow « commande entamée ».

## 3. Navigation abandonnée — déclencheur « Viewed Product »

| # | Délai | Format | Rôle | Blocs |
|---|---|---|---|---|
| 1 | 2 h | visuel | « Vous regardiez… » | hero + bouton → **produit vu** (`K.viewed_product`) → 3 arguments → avis |
| 2 | 24 h | visuel | Pourquoi cette marque | hero → **produit vu** → tableau nous / les autres → réassurance |
| 3 | 72 h | visuel | Le petit geste | hero avec code → **produit vu** → coupon |

Filtre : pas de commande depuis 30 jours, pas déjà dans un flow d'abandon.

## 4. Welcome — déclencheur : inscription à la liste (pop-up)

Un seul code de bienvenue (exemple : BIENVENUE10), annoncé dès le premier email, valable 7 jours.

| # | Délai | Format | Rôle | Blocs |
|---|---|---|---|---|
| 1 | tout de suite | visuel | L'offre + la marque | barre « encore 7 jours » → hero avec code (un humain sur la photo) → 3 arguments → catégories → ce qui vient avec la commande |
| 2 | J+1 | visuel | Pourquoi ce produit | hero → le problème qu'il règle, en 3 points → sélecteur d'usage → section packaging |
| 3 | J+3 | texte fondateur | L'histoire, le geste | mot du fondateur, le code rappelé, « répondez-moi », photo ronde |
| 4 | J+5 | visuel | La preuve | hero « La parole est à nos clients » → 3 avis → trio de chiffres → « encore 2 jours » |
| 5 | J+7 | visuel | Dernier jour | hero court → coupon → FAQ → catégories |

## 5. Après achat — déclencheur « Placed Order » puis « Fulfilled Order »

| # | Moment | Format | Rôle |
|---|---|---|---|
| 1 | à la commande | texte | Merci, ce qui se passe maintenant (préparation, délai de livraison de `MARQUE.md`, suivi), ce qui est glissé dans le colis |
| 2 | à l'expédition + 2 j | visuel | Bien démarrer : comment utiliser, entretenir ou ranger le produit (lien vers le guide du site s'il existe) |
| 3 | livraison + 7 j | visuel | Demande d'avis (un seul bouton) |
| 4 | livraison + 21 j | visuel | Le produit suivant : le produit complémentaire de celui acheté, dans une autre catégorie |

## 6. Cross-sell et winback

- **Cross-sell** (J+30 après livraison) : 2 emails, un produit complémentaire par email, choisi selon
  l'achat. Pas de remise au premier.
- **Winback** (aucune commande depuis 120 jours, a déjà acheté) : « Cela faisait longtemps » (nouveautés,
  grille), puis une remise courte, puis le mot du fondateur. Le délai de 120 jours s'ajuste au cycle de
  rachat du produit (plus court pour un consommable, plus long pour un objet durable).

## 7. Inscription à la liste VIP

Email unique, envoyé à l'inscription sur la page VIP d'un lancement : « Votre accès est confirmé », la
date et l'heure d'ouverture, ce que seuls les VIP auront, « ajoutez-nous à vos contacts ».
Voir `lancement-vip.md`.

## Pour chaque flow, avant de construire

1. Lire dans Klaviyo le flow existant sur le même déclencheur (délais, filtres, expéditeur, chiffres).
2. Écrire la maquette grise (process, étape 2) et la faire valider.
3. Construire, relire, pousser en brouillon ; le nouveau flow vit à côté de l'ancien jusqu'à l'accord
   pour basculer.
