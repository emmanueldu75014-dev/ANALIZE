# Patrons de design et de contenu — ce que font les bons emails

Tiré de trois sources : une trentaine de maquettes d'agence (welcome, abandon, post-achat, winback,
campagnes, sur plusieurs marques), l'étude de 14 emails de grosses marques (HTML lu un par un) et de
150 objets de campagnes. Ce fichier dit **quoi mettre et dans quel ordre**. Les règles de finition
(raccords, hauteurs, recadrages) restent dans `design-rules.md`.

## 1. Le haut de l'email : l'ordre ne change pas

Tout ce qui fait cliquer tient dans le premier écran d'un téléphone (~600 px de haut à 600 de large) :

1. **Barre d'offre** (une ligne) : l'offre + l'échéance. « −10 % avec BIENVENUE10 · encore 4 jours ».
2. **Logo**, petit, centré.
3. **Sur-titre** (2 à 4 mots, capitales espacées) : dit de quel email il s'agit.
4. **Titre** : une idée, 2 lignes au plus.
5. **Une phrase** de soutien (facultative).
6. **Le code**, dans une pastille en pointillés, s'il y en a un.
7. **Le bouton.** Toujours au-dessus de l'image. Son libellé dit ce qu'on obtient, avec l'offre entre
   parenthèses quand il y en a une : « Retrouver ma sélection », « Découvrir (−10 %) ».
8. **L'image hero**, qui démarre juste sous le bouton, sans bande vide. Elle est cliquable.

Interdits : une image de 900 px avant le premier bouton ; deux boutons concurrents dans le hero.

**Deux heros, en alternance** d'un email à l'autre :
- le **hero à dégradé** : le texte sur une bande unie, la photo dessous, son haut fondu dans la bande ;
- le **hero sur photo** (`hero_overlay`) : le texte posé directement sur la photo, **sans dégradé**, sur
  une zone calme de l'image (ciel, mur, fond uni). Le premier écran reste le même : titre, code, bouton.

Dans les deux cas : **jamais un dégradé ou un texte qui coupe un visage**. Si la seule zone libre est sur
la personne, on prend l'autre hero.

**Un humain sur les images du haut** quand c'est possible : une main qui tient le produit, une personne
qui l'utilise. Un visage ou une main fait plus cliquer qu'un packshot. Priorité au welcome et à la
commande entamée.

Sur 14 emails de grosses marques, 10 ont un lien d'achat dans les deux premiers blocs ; ceux qui ne
l'ont pas (une grille après sept bandeaux, par exemple) sont les moins lisibles.

## 2. Le bouton revient

Un bouton après **chaque** section, pas seulement en haut et en bas. Sous les boutons du milieu et de la
fin, une micro-ligne : « L'offre se termine dans 3 jours · code BIENVENUE10 ». Toutes les images sont des
liens vers la même destination que le bouton.

## 3. Un email = un rôle

Ne pas tout dire dans le premier. Chaque email d'un flow a un seul travail, et l'offre reste visible
partout avec un compte à rebours qui descend d'email en email (« 6 jours », « 4 jours », « ce soir »).

| Rôle | Ce qu'on y met |
|---|---|
| L'offre + la marque | le code, 3 arguments, les catégories ou best-sellers |
| L'histoire | le fondateur ou la fabrication, « pourquoi nous » |
| Le problème expliqué | pourquoi il arrive, en 3 points ou 3 étapes ; un schéma annoté du produit |
| Nous / les autres | un tableau de comparaison, 4 à 6 lignes |
| Les objections | une FAQ en bulles de conversation ou en cartes |
| La preuve | avis avec photo, note, logos presse, contenus clients |
| Dernière chance | l'offre seule, l'heure de fin, un avis |
| Mot du fondateur | texte brut, pas d'image, un lien souligné, signé du prénom |

Alterner : visuel, visuel, **texte fondateur**, visuel. Les emails en texte brut comptent souvent parmi
ceux qui vendent le plus : ne jamais les supprimer pour « faire plus beau ».

**Le fondateur revient régulièrement** : un mot en texte brut toutes les trois ou quatre emails, et dans
les emails visuels un bloc `founder_box` (quelques lignes, sa **photo ronde** en signature, son prénom).
Une marque avec un visage vend mieux qu'un logo.

## 4. Des emails longs, chargés de preuves

Un email qui vend n'est pas une affiche. Sous le premier écran, il construit la confiance :
- **des avis** (vrais, avec prénom et produit acheté) ;
- **les garanties** : livraison, retours, garantie, service client — en tuiles ou dans `value_stack` ;
- **ce qui vient avec chaque commande** (voir `offre-irresistible.md`) : chaque élément, sa valeur, une
  ligne de total, puis le prix ;
- **la vision de la marque** : pourquoi elle existe, ce qu'elle refuse de faire, en trois lignes ;
- **le fondateur**, avec sa photo ronde.

Cinq blocs au plus sous le hero dans les emails courts (abandon, dernière chance) ; un email de welcome
ou de lancement peut en porter sept ou huit, tant que l'image et le texte alternent et qu'un bouton
suit chaque section.

## 5. Plusieurs catégories, pas un seul produit

Chaque email pousse **les catégories** de la boutique (bloc `categories()`), pas uniquement le produit
phare. Une rangée de 3 ou 4 tuiles, chacune vers sa collection, et de temps en temps une tuile
« best-sellers ». Les parts de chaque catégorie dans les images sont fixées dans `MARQUE.md` : les
respecter sur l'ensemble d'un flow ou d'un mois de campagnes.

Exemple (marque de bougies, pour illustrer) : bougies, diffuseurs, recharges, et une tuile best-sellers.

## 6. La section packaging

Le colis est un argument. Une section dédiée, avec les **vraies photos** du site : l'emballage, ce qui
est glissé dedans (carte, échantillon, pochette, certificat, mot manuscrit…), l'état dans lequel le produit
arrive. Elle a sa place dans le welcome, la commande entamée et les emails cadeau. Le contenu exact vient
de `MARQUE.md` : ne rien promettre qui ne soit pas dans le colis.

## 7. La bibliothèque de blocs

Sous le hero, on assemble (image et texte en alternance) :

- **Bloc produit dynamique** (panier, commande entamée, produit vu) — voir § 8. Obligatoire dans tout
  email d'abandon.
- **Coupon** : ticket d'une rangée, l'offre à gauche, le code à droite, séparés par un pointillé.
- **Grille produits** 2 colonnes : photo carrée, nom, catégorie ou prix, bouton. 4 ou 6 produits.
- **Catégories** : 3 ou 4 tuiles, chacune vers sa collection.
- **Trio de chiffres** : « [n] avis · [n] jours pour changer d'avis · [n] ans de garantie », chiffres
  pris dans `MARQUE.md`.
- **3 étapes** numérotées, une photo par étape.
- **Cartes d'arguments** (2×2), icône + titre + une ligne, toutes de la même hauteur.
- **Tableau nous / les autres.**
- **Avis** : étoiles, citation courte, prénom + initiale, vignette du produit acheté ; photo d'un côté,
  texte de l'autre, en alternant.
- **Schéma annoté** : le produit au centre, 3 ou 4 légendes fléchées.
- **Ce qui vient avec chaque commande** (`value_stack`) : la liste, la valeur de chaque élément, le total.
- **Bloc fondateur** (`founder_box`) : quelques lignes, photo ronde, signature.
- **Bloc image + texte** (`split`) : la section packaging, la fabrication, la vision.
- **FAQ** : 3 questions, les vraies objections du service client.
- **Barre de réassurance** : livraison, retours, garantie, service client. 4 tuiles sur une rangée.
- **Sélecteur d'usage** : « pour soi / pour offrir / pour voyager », chaque tuile mène à sa collection.
- **Paliers** : « dès 50 € … dès 100 € … », pour une offre à seuils.
- **Pied fixe**, identique dans tous les emails : logo, liens utiles, phrase de garantie, réseaux,
  désinscription.

## 8. Le bloc produit dynamique (emails d'abandon) — obligatoire

Un email de panier abandonné, de commande entamée ou de navigation abandonnée **montre le produit que la
personne a laissé** : sa photo, son nom, son prix, un bouton qui la ramène au panier. Sans lui, l'email
est une pub ; avec lui, c'est un rappel personnel. Sur 3 emails d'abandon de grosses marques étudiés,
aucun n'affichait clairement le panier : c'est un endroit où l'on fait mieux qu'elles à peu de frais.

- **Où** : juste sous le hero et son bouton. Pas en bas après trois paragraphes.
- **Quoi** : une carte bordée, photo à gauche (160 à 200 px), à droite le nom, « Quantité : n », le prix,
  et un bouton plein. Une carte par article, boucle sur les articles.
- **Comment** : on laisse les balises Klaviyo dans le HTML ; elles ne se remplissent que dans un flow
  déclenché par l'événement correspondant. Balises d'un flow « commande entamée » Shopify (le prix d'une
  ligne, `{% currency_format item.line_price|floatformat:2 %}`, est la balise standard de Klaviyo : à
  contrôler dans l'aperçu Klaviyo avec un vrai profil) :

```
{% for item in event.extra.line_items %}
  image    {% if item.product.variant.images.0.src %}{{ item.product.variant.images.0.src }}{% else %}{{ item.product.images.0.src|missing_product_image }}{% endif %}
  nom      {{ item.product.title }}
  quantité {{ item.quantity|floatformat:'0' }}
{% endfor %}
lien qui reconstruit le panier :
{{ organization.url|trim_slash }}/cart/{% for item in event.extra.line_items %}{{ item.variant_id }}:{{ item.quantity|floatformat:'0' }}{% if not forloop.last %},{% endif %}{% endfor %}?checkout[email]={{ email }}
navigation abandonnée (événement « Viewed Product ») :
  image {{ event.ImageURL }} · nom {{ event.Name }} · prix {{ event.Price }} · lien {{ event.URL }}
```

- **Avant de s'en servir** : lire dans Klaviyo un flow du compte déjà en service sur le même événement,
  et vérifier que les noms de propriétés sont les mêmes (ils varient selon l'intégration).
- **L'aperçu local** remplace les balises par un produit d'exemple (`cart_example` de `brand.json`),
  sinon la carte paraît cassée.
- **Avant d'activer** : ouvrir l'aperçu Klaviyo avec un profil qui a vraiment déclenché l'événement et
  regarder la carte. Une carte vide en production est pire que pas de carte.

## 9. Les images

- **Une image par idée**, et elle montre l'idée : le produit en situation pour le désir, le détail
  (matière, finition, couture) pour la qualité, la main ou la personne pour l'échelle.
- **Adapter, pas poser** : recadrer chaque photo sur le produit, à la bonne proportion pour sa place
  (hero ~4:3 à 1:1, vignettes carrées, bandeau 3:1). Ne jamais étirer, ne jamais laisser de bord vide.
- **Même lumière dans un email** : ne pas mélanger un packshot fond blanc et une ambiance chaude dans la
  même grille.
- **Le fond de l'image rejoint le fond de l'email** (fondu en haut et en bas) quand elle touche une bande
  de couleur.
- **Poids** : JPEG ~1200 px de large, 150 à 250 Ko. PNG seulement pour un logo ou un détourage.
- **Texte dans l'image** : jamais pour le titre, le code ou le bouton (illisible si les images sont
  bloquées, et ne se corrige pas). Les grosses marques le font (9 emails sur 14 ont le titre dans
  l'image, 6 n'ont aucun texte réel) : c'est plus joli en capture, mais le texte réel se lit dans tous
  les cas et se corrige en une ligne. Le hero sur photo pose du vrai texte HTML sur l'image de fond.

## 10. Un système visuel par marque

Un thème fort, tenu partout : 2 couleurs + 1 accent, une police de titres, une de texte, un motif de
séparation (filet fin, vague, bord déchiré, pointillés), un style de bouton. Les campagnes saisonnières
rhabillent le même squelette (couleur d'accent, motif, photo), elles ne le reconstruisent pas.

## 11. Maquette grise d'abord

Avant le design : une liste par email — objet, texte d'aperçu, rôle, blocs dans l'ordre, libellé du
bouton. On valide ça, puis seulement on dessine. Une correction sur la maquette coûte une minute, sur le
design une heure.

## 12. Ce que font les grosses marques (campagnes)

- **Cadence** : de 1 à 7 emails par semaine selon la marque. Pour démarrer : 2 par semaine
  (`delivrabilite.md`).
- **Un lancement = une suite**, jamais un envoi : « bientôt » → « c'est là » → « au cas où vous l'auriez
  manqué » (2 jours après) → « déjà en rupture ».
- **Une promo = une suite** : « ça commence » → « stock bas » → « ça se termine bientôt » → « ce soir » →
  « prolongé de 24 h ».
- **Le fondateur écrit en texte brut** au milieu des visuels (« [Prénom], fondateur, encore moi… »).
- **Le crédit offert** : « on vient de déposer 5 € sur votre compte, 2 jours » puis « expire ce soir ».
- **Le retour en stock** est un email à part entière (« il est revenu »), souvent rejoué deux fois.
- **Objets** : courts, une idée, l'échéance ou le chiffre en premier quand c'est une promo.
- Largeur 600 px pour 8 emails sur 14 (700 pour 3) ; versions mobiles par media queries pour 13 sur 14.

## 13. La rareté d'un lancement est un scénario écrit à l'avance

Les compteurs d'un lancement (« 100 places », « 53 », « 26 », « 19 codes encore actifs ») sont écrits
une fois pour toute la séquence, à l'échelle de la base, parce que tous les emails sont programmés avant
le jour J et ne se modifient pas en direct. On prépare un tableau dégressif (un chiffre par envoi) et on
le suit dans chaque email, SMS et bandeau du site, pour que tout raconte la même histoire. Option : poser
une vraie limite d'utilisation sur le code dans la boutique, pour que « les N premières commandes » soit
exact.
