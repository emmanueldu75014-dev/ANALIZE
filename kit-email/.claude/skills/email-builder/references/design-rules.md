# Règles de finition — chacune a coûté une correction

Relire avant chaque rendu. `design-patterns.md` dit quoi mettre ; ici, comment le finir.
Quand le propriétaire corrige un email, ajouter une ligne à la fin, avec la date.

1. **Le premier écran** : barre d'offre → logo → sur-titre → titre → une phrase → code → **bouton** →
   image. Le premier bouton est au-dessus de l'image, visible sans défiler sur un téléphone.
2. **Tout email d'abandon porte le bloc produit dynamique**, juste sous le hero (`K.cart()` ou
   `K.viewed_product()`). Aperçu local avec un produit d'exemple ; avant d'activer, aperçu Klaviyo avec un
   profil qui a vraiment déclenché l'événement.
3. **Texte et image** : avec le hero à dégradé, titre, code et bouton sont du vrai texte sur une bande
   unie, l'image suit. Avec le hero sur photo (`hero_overlay` + `images.overlay_image`), le texte est du
   vrai texte HTML posé sur une zone calme de la photo, sans dégradé. Jamais de texte dans le fichier
   image lui-même.
4. **Alterner les heros** : un email sur deux avec le hero à dégradé, l'autre avec le texte sur la photo.
5. **Jamais un dégradé ou un texte sur un visage.** Recadrer, ou changer de hero.
6. **L'image du hero démarre juste sous le bouton**, sans bande vide, et son haut se fond dans la bande
   (`images.hero_image`). Recadrage centré sur le produit ; jamais d'étirement, jamais de bord noir.
7. **Un humain sur les images du haut** dès que possible (une main, une personne qui utilise le produit),
   en priorité dans le welcome et la commande entamée.
8. **Un bouton après chaque section**, même destination partout ; toutes les images sont des liens.
9. **Image et texte en alternance** sous le hero ; cinq blocs au plus dans un email court, plus dans un
   email de welcome ou de lancement. Jamais deux rangées de cartes d'affilée. Un paragraphe = trois
   lignes au plus.
10. **Les cartes d'une même rangée ont la même hauteur** : fond et bordure portés par les cellules d'une
    seule rangée de tableau (comme `K.tiles`), pas par un tableau par carte.
11. **Cartes à bord arrondi ou encadrées** : `border-collapse:separate`, sinon le bord disparaît.
12. **Email visuel figé à 600 px** (`<meta name="viewport" content="width=600">`, aucune media query) : le
    téléphone réduit l'email d'un bloc, rien ne se réorganise. Donc écrire grand : texte 16 px, titres 30
    à 40 px. Le mot du fondateur, lui, est un texte simple qui s'adapte.
13. **Icônes** : de vraies icônes (`scripts/icons.py`), en rapport avec le texte. Pas d'emoji à la place.
14. **Avis** : étoiles, citation exacte, prénom + initiale, produit acheté ; photo d'un côté, texte de
    l'autre, en alternant ; jamais les mêmes avis dans deux emails d'un même flow.
15. **Mot du fondateur** : texte brut, pas de logo, un seul lien souligné, signature « Prénom / Fondateur »
    avec sa photo ronde, désinscription. Jamais d'emoji dans son objet.
16. **Coupon** : ticket d'une rangée (`K.coupon`), offre à gauche, code à droite. Le code est aussi écrit
    en texte dans le hero.
17. **Barre d'offre** : elle donne une raison d'ouvrir le site (offre, échéance, cadeau), pas un slogan.
18. **Le pied est le même partout** (`K.footer`).
19. **Objets** : une idée, moins de 45 caractères si possible, un emoji au plus et pas à chaque email.
    Le texte d'aperçu complète l'objet, il ne le répète pas.
20. **Les chiffres de la marque** viennent de `MARQUE.md`. Les compteurs d'un lancement suivent le
    scénario de `lancement-vip.md`.
21. **Français** : espaces insécables avant « : ; ? ! » et dans les guillemets « … », pas de majuscule à
    chaque mot dans les titres (« Votre sélection vous attend », pas « Votre Sélection Vous Attend »).
22. **Refaire la capture après chaque régénération** : une vieille capture ment.
23. **Le copy est écrit en français, pas traduit** (« Reprendre ma commande » sur un bouton sonne
    traduit). Relire chaque phrase à voix haute ; bannir les calques de l'anglais ; un bouton = un verbe
    et ce qu'on obtient. Tout est dans `copy.md`, à lire avant d'écrire une ligne.
24. **Plusieurs catégories dans chaque email** (bloc `categories()`), pas un seul type de produit ; les
    parts de chaque catégorie dans les images suivent `MARQUE.md`.
25. **Des emails plus longs, plus de confiance** : avis, garanties (`value_stack`), fondateur
    (`founder_box`), vision de la marque.
26. **Une section packaging** détaillée, avec les vraies photos du site et seulement ce qui est vraiment
    dans le colis (`MARQUE.md`).
27. **La valeur avant le prix** dans les emails qui vendent (welcome, commande entamée, panier,
    navigation) : voir `offre-irresistible.md`.

## Corrections du propriétaire
(Une ligne par correction, avec la date.)
- **Avis clients** : un avis illustré prend une vraie photo envoyée par un client (avis Judge.me, Shopify, etc.), jamais une photo du catalogue ni une image générée. Même catégorie que l'avis, même produit quand c'est possible.
