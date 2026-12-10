# Le process, étape par étape

Le propriétaire valide entre chaque étape. Ne pas sauter une validation, ne pas en inventer d'autres.

## 0. La marque est connue
`marque/MARQUE.md` est rempli et validé, `marque/brand.json` existe. Sinon : onboarding d'abord
(`CLAUDE.md`, « Première session »).

## 1. Le brief (une question au plus)
Ce qu'on envoie (flow ou campagne), à qui, à quel moment, le message, l'offre et son code, combien
d'emails. S'il manque une seule information qui change tout, la demander. Le reste : proposer.

## 2. La maquette grise
Une liste par email : **objet · texte d'aperçu · rôle · blocs dans l'ordre · libellé du bouton ·
destination**. Pour un flow, ajouter le délai et la condition de sortie (« a commandé »). Pour un
lancement, ajouter le compteur du jour (voir `lancement-vip.md`). Pour une campagne, ajouter le segment
et les exclusions (voir `delivrabilite.md`). On valide ce tableau avant tout design.

## 3. La construction
- Un fichier `emails/<flow>/build.py` : une liste de blocs de `scripts/blocks.py`, puis `K.write(...)`.
  Le premier email construit sert de modèle aux suivants.
- Les images : choisir dans `marque/photos/` (regarder la planche), recadrer avec `scripts/images.py`.
  S'il manque une image, voir `visuels.md`.
- `python3 emails/<flow>/build.py` écrit `<nom>.html` (pour Klaviyo) et `<nom>.preview.html` (à montrer).
- `python3 .claude/skills/email-builder/scripts/render.py emails/<flow>/<nom>.preview.html` écrit la
  capture entière et le premier écran mobile.

## 4. La relecture (avant de montrer)
Regarder les deux captures et cocher :
- le bouton est visible sur le premier écran mobile, au-dessus de l'image ;
- email d'abandon : la carte produit est juste sous le hero ;
- un bouton après chaque section ; toutes les images cliquables ;
- cinq blocs au plus sous le hero, image et texte en alternance ;
- les cartes d'une même rangée ont la même hauteur ; aucun mot seul sur une ligne dans un titre ;
- plusieurs catégories de produits sont poussées, pas une seule (voir les parts dans `MARQUE.md`) ;
- chaque chiffre vient de `MARQUE.md` ; chaque lien répond (les tester) et aucun ne mène à une autre
  langue que le français ;
- les balises `{% %}` sont équilibrées (autant de `for` que d'`endfor`, de `if` que d'`endif`).

## 5. Le code promo (s'il y en a un)
Le créer dans Shopify seulement après accord. Vérifier : date de début passée, ce à quoi il s'applique,
cumul ou non avec les autres remises, limite d'utilisation. Le tester sur un vrai panier avant de
l'écrire dans un email. Lien qui applique le code tout seul : `/discount/CODE?redirect=/collections/…`.

## 6. Le brouillon dans Klaviyo (premier accord)
`python3 .claude/skills/email-builder/scripts/push_klaviyo.py images` puis `templates <flow>`.
Relire ce qui est arrivé : nom du template, images en ligne, lien de désinscription présent.
Le rattachement au flow ou à la campagne se fait en brouillon (voir `klaviyo.md`).

## 7. La vérification finale
- Aperçu Klaviyo avec un **profil réel** pour tout bloc dynamique (la carte produit se remplit ?).
- Un envoi test depuis l'interface Klaviyo vers la boîte du propriétaire (l'API n'en propose pas).
- Flow : le déclencheur testé sur les dernières commandes ou paniers ; pas de doublon avec un autre flow
  sur le même déclencheur ; expéditeur et délais relus.
- Campagne : taille du segment relue (un segment à 0 est un filtre faux), exclusions (non-ouvreurs,
  rebonds), heure d'envoi. Jamais toute la base.

## 8. L'activation (second accord) et le suivi
Activer ou programmer. Noter la date. Regarder les chiffres à J+7 : reçus, clics, commandes, chiffre
d'affaires par destinataire, plaintes et désinscriptions (seuils dans `delivrabilite.md`). Tant qu'un
email n'a pas 100 envois, ne rien conclure.
