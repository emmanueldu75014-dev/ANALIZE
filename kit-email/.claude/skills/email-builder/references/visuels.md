# Les visuels

## 1. D'abord les photos de la marque
`marque/photos/` reçoit les photos d'ambiance de la marque (fournies par le fondateur ou tirées du site
pendant l'onboarding). Faire une planche (`_planche.jpg`) et noter le produit de chaque photo
(`selection.json`). Repérer le registre commun (lumière, fonds, couleurs) : c'est celui de la marque.
Les photos des fiches produit sont aussi disponibles par l'API Shopify.

Choisir : **le produit dont parle l'email**, pas le plus joli. Un email sur une catégorie montre cette
catégorie. Sur l'ensemble d'un flow, respecter les parts de chaque catégorie fixées dans `MARQUE.md`.
Pour les images du haut, préférer une photo avec **un humain** (une main, une personne qui utilise le
produit).

## 2. Recadrer, toujours
`scripts/images.py` :
- `hero_image(src, out, ratio, center)` : image du hero à dégradé, 1200 px, haut fondu dans la bande.
  `ratio` 0,60 à 0,70 (plus haut, elle mange l'écran). `center` = où se trouve le produit dans la photo.
- `overlay_image(src, out, ratio, center)` : fond du hero avec le texte posé sur la photo. Choisir une
  photo avec une zone calme pour le texte, loin des visages.
- `square(src, out, center, zoom)` : vignettes d'avis et de grille.
Regarder le résultat : le produit entier, rien de coupé, pas de bord vide, aucun visage sous le texte.

## 3. Générer une image (Kie) seulement s'il en manque une
Clé : `KIE_API_KEY` dans `.env` (facultative). Cas typiques : un bandeau d'événement pour un lancement,
une main qui tient le produit, une personne qui l'utilise, un paquet cadeau, un portrait de dos du
fondateur à son bureau.
- Partir d'une photo réelle du produit en **image de référence** : le produit doit rester exact
  (forme, couleur, logo, détails). Vérifier ce point sur chaque image générée ; une image où le produit
  a changé part à la poubelle.
- Décrire la scène dans le registre des photos existantes (lumière, matières, décor, profondeur de
  champ), format 4:3 ou carré.
- Jamais de texte dans l'image. Jamais d'autre marque reconnaissable au premier plan.
- Pas de faux clients : un avis s'illustre par la photo du produit acheté, pas par un visage généré.
- Garder le prompt et la référence à côté de l'image (`marque/visuels/<nom>.txt`) pour pouvoir refaire.

## 4. Poids et format
JPEG, 1200 px de large pour un hero, 600 px pour une vignette, 150 à 250 Ko. PNG pour les logos et les
icônes seulement. Pas de GIF de plus de 1 Mo.

## 5. Icônes
`scripts/icons.py` transforme les SVG de `marque/assets/icons/` (jeu Lucide, licence ISC) en PNG à la
couleur de la marque. Pour une nouvelle icône : ajouter son SVG, relancer le script.
