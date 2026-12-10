# Un lancement avec liste VIP et coupons limités

La mécanique qui donne les meilleures campagnes de l'année dans la plupart des boutiques. On la joue pour
le Black Friday et pour le Nouvel An (et pour un anniversaire de marque) : tôt, sur plusieurs jours, et
entièrement préparée à l'avance.
Ce n'est pas une remise, c'est un **événement** : une ouverture datée, une fermeture datée, un nombre
limité de places puis de codes.

## 1. Pourquoi ça marche : cinq leviers

| Levier | Comment on le montre |
|---|---|
| Rareté | un nombre limité de codes le jour J |
| Exclusivité | les membres VIP entrent 2 heures avant tout le monde |
| Preuve sociale | les places qui se remplissent, visibles sur la page et dans les emails |
| Urgence | un compteur qui descend, une heure de fin |
| Peur de manquer | début net, fin nette : après, c'est fini |

La liste VIP a deux rôles : elle réchauffe et regroupe les acheteurs les plus chauds avant l'ouverture,
et elle sert de **thermomètre** : le nombre d'inscrits annonce la taille du lancement (§ 4.6).

## 2. L'offre (décidée par le fondateur, avant tout le reste)

La recette d'une offre de lancement :
1. **un code réservé à l'événement**, plus fort que tout ce qu'on fait dans l'année ;
2. **des cadeaux par-dessus**, qui ont de la valeur pour le client et coûtent peu, par paliers de panier
   (exemple pour une marque de bougies : une bougie de voyage dès 60 €, une boîte d'allumettes dès
   100 €) ; chacun répond à une objection (`offre-irresistible.md`) ;
3. **la livraison offerte** (si elle l'est déjà, on la redit) ;
4. **un plafond** : nombre de codes ou de pièces, avec un compteur ;
5. **un nom** qui en fait un événement et non une promotion : « La Vente Privée <MARQUE> », « Les 100
   codes <MARQUE> ».

C'est la rareté du code, pas la taille de la remise, qui crée l'urgence.
**Black Friday** : un lot à gagner peut s'ajouter à cette recette (le fondateur décide s'il y en a un et
lequel). L'offre se règle avec le fondateur dans `offre-black-friday.md` avant d'écrire un email.
Les pourcentages affichés (« jusqu'à −X % ») sont à faire valider par le fondateur : en France, une
réduction annoncée se calcule sur le prix le plus bas des 30 derniers jours.

## 3. Les trois temps

| Temps | Ce qui se passe |
|---|---|
| Avant (J−10 → J−1) | On ouvre la liste VIP et on la remplit en annonçant une offre qu'on ne dévoile qu'à moitié. |
| Le week-end (J → J+2) | On ouvre à tous les actifs, les VIP d'abord. Trois envois par jour, le compteur de codes descend. |
| Prolongation et clôture | Une prolongation (codes réactivés), la clôture avec le merci du fondateur, puis un Cyber Monday léger. |

## 4. Remplir la liste VIP

Objectif : faire entrer le plus de monde possible dans une liste dédiée avant l'ouverture.

### 4.1 Dans Klaviyo
- Une liste : « VIP — Black Friday [année] ».
- Un formulaire **pleine page** qui l'alimente. Champs : e-mail, prénom, téléphone (facultatif ; c'est
  lui qui construit la base SMS, avec la case de consentement).
- L'email de confirmation, déclenché par l'entrée dans la liste (§ 4.4).
- Un segment « actifs 60 jours, pas encore VIP » (voir `delivrabilite.md`) : il reçoit les teasers à
  partir du deuxième.

### 4.2 La page VIP (à mettre en ligne à J−10)
Sobre, sombre, très contrastée. De haut en bas :

| Élément | Texte (à adapter) |
|---|---|
| Logo | en haut, centré |
| Date | [Jour et date du lancement] · 9 h |
| Titre | La Vente Privée <MARQUE>. 200 places. |
| Sous-titre | Notre plus belle offre de l'année, réservée aux membres de la liste. Ils y accèdent 2 heures avant l'ouverture au public. |
| Formulaire | E-mail · Prénom · Téléphone (pour être prévenu par SMS) |
| Bouton | Réserver ma place |
| Barre de places | « 147 places sur 200 déjà réservées » (suit le scénario du § 5) |
| Trois avantages | L'offre la plus haute de l'année · Les cadeaux <MARQUE> offerts · Votre commande préparée et expédiée en priorité |
| Pied | Les inscriptions ferment dès que les 200 places sont prises. |

On ne dit pas le montant de la remise sur la page : on l'annonce par email à J−3.

### 4.3 Toutes les portes d'entrée (pas seulement les emails)

| Porte | Quoi | Quand |
|---|---|---|
| Les teasers | 5 emails, chacun avec un seul bouton : « Réserver ma place » | J−9 → J−1 |
| Le pop-up du site | il remplace le pop-up de bienvenue : « Vente Privée <MARQUE> : réservez votre place », e-mail puis téléphone en deuxième étape | J−10 → J−1 |
| La barre d'annonce du site | « Vente Privée le [date] · 200 places · Réserver la mienne » | J−10 → J−1 |
| Un bandeau dans tous les flows | un bloc ajouté sous le hero du welcome, des abandons et de l'après-achat, qui renvoie à la page VIP | J−10 → J−1 |
| Le pied des campagnes | la même ligne dans les deux campagnes habituelles de la période | J−16 → J−10 : non ; ensuite oui |
| Le SMS | un message à la base SMS existante | J−7 et J−2 |
| Après une commande | sur la page de remerciement et dans l'email de confirmation : « Vous êtes client : votre place VIP vous est réservée, confirmez-la » | J−10 → J−1 |
| Instagram et publicité | une story épinglée et, s'il y a un budget, une publicité de reciblage vers la page VIP | J−7 → J−1 |
| Le service client | une ligne en signature des réponses | J−10 → J−1 |

### 4.4 L'email de confirmation (envoyé à l'inscription)
Objet : « Votre place est réservée ». Court, visuel sobre :
> **Vous êtes sur la liste.**
> Votre accès à la Vente Privée <MARQUE> est confirmé.
> [Jour et date], à 9 h, vous recevrez un e-mail avec votre accès personnel et votre code, deux
> heures avant l'ouverture au public. Tout sera dévoilé à ce moment-là.
> D'ici là, ajoutez cette adresse à vos contacts pour ne pas manquer l'ouverture.

Puis les trois avantages VIP. Pas de bouton d'achat : rien n'est encore ouvert.

### 4.5 Relancer ceux qui ne s'inscrivent pas
- Chaque teaser exclut les inscrits : ils ne reçoivent plus « rejoignez la liste ».
- 24 heures après un teaser, le renvoyer **aux non-ouvreurs avec un autre objet**.
- Segment « a cliqué un teaser, pas inscrit » : il reçoit le teaser 5 en premier.
- Ne pas afficher l'offre sur le site avant l'heure d'ouverture : les VIP perdraient leur avance.

### 4.6 Le thermomètre
Le nombre d'inscrits, rapporté au segment des actifs à 90 jours, annonce le lancement :

| Inscrits VIP, en part des actifs à 90 jours | Lecture |
|---|---|
| 3 % | lancement correct |
| 8 % | très bon |
| 16 % et plus | exceptionnel |

À relever chaque matin pendant les teasers. Sous 3 % à J−4 : ajouter un envoi et le SMS.

## 5. Le scénario des compteurs (à écrire une fois, avant tout)

Tous les emails sont programmés avant le jour J : les compteurs ne se changent pas en direct. On écrit
donc **un tableau**, à l'échelle de la base, et chaque email, SMS, pop-up, page VIP et bandeau du site le
suit, pour que tout raconte la même histoire. Le plus simple pour que le dernier chiffre soit exact :
donner au code, dans Shopify, une limite d'utilisation égale au nombre de codes annoncé.

| Envoi | Compteur annoncé |
|---|---|
| Teaser 1 (J−9) | « 200 places seulement » |
| Teaser 2 (J−7) | « 100 places restantes » |
| Teaser 3 (J−5) | « plus que 53 places » |
| Teaser 4 (J−3) | « 26 places. 3 jours. » |
| Teaser 5 (J−1) | « nous avons rouvert 30 places », puis « c'est pour demain » |
| Jour J, 12 h | « 100 codes ce matin, il en reste 60 » |
| Jour J, 19 h | « il reste 20 codes » |
| J+1, 9 h | « 41 codes n'ont pas été utilisés : nous les réactivons pour les 41 prochaines commandes » |
| J+1, 19 h | « il reste 19 codes actifs » |
| J+2, 9 h | « plus que 8 codes » |
| J+2, 19 h | « ce soir, minuit » |

## 6. Le calendrier (J = le Black Friday ; vendredi 27 novembre en 2026)

| Jour | Heure | Format | À qui | Objet (proposition) | Ce qu'il fait |
|---|---|---|---|---|---|
| J−16, J−13 | 10 h | visuel | actifs 30 j | (campagnes habituelles) | ne pas parler de l'événement |
| J−10 | — | — | — | — | page VIP, pop-up et barre du site en ligne |
| J−9 | 10 h | **texte** | actifs 60 j | Une invitation privée (200 places) | l'annonce, le lien de la page VIP |
| J−7 | 10 h | visuel + SMS | non-inscrits | Ce que seuls les membres VIP recevront | les trois avantages, les cadeaux en photo |
| J−5 | 18 h | **texte** | non-inscrits | Il reste 53 places | le compteur |
| J−3 | 10 h | visuel | actifs 90 j | 26 places. 3 jours. | **on dévoile l'offre** : le code, le nombre de codes |
| J−2 | 10 h | SMS | base SMS | — | l'avance de 2 heures pour les VIP |
| J−1 | 9 h | **texte fondateur** | non-inscrits | Nous avons rouvert 30 places | la dernière porte |
| J−1 | 18 h | visuel | actifs 90 j | C'est pour demain, 9 h | « préparez-vous », l'heure, les cadeaux |
| **J** | 9 h | visuel + SMS | **VIP** | Votre code VIP est arrivé | le code dans le hero, le bouton, les cadeaux, les collections |
| J | 11 h | visuel | le reste des actifs | La Vente Privée est ouverte | la même offre, 2 heures après |
| J | 12 h | **texte fondateur** | n'ont pas commandé | Pourquoi je tenais à cette vente | l'histoire, « il reste 60 codes » |
| J | 19 h | visuel + SMS | n'ont pas commandé | Il reste 20 codes | le compteur en grand |
| J+1 | 9 h | texte | n'ont pas commandé | 41 codes n'ont pas été utilisés | la prolongation : on les réactive |
| J+1 | 12 h | visuel | n'ont pas commandé | Le produit le plus demandé depuis hier | un produit, la preuve |
| J+1 | 19 h | texte + SMS | n'ont pas commandé | Il reste 19 codes | le compteur |
| J+2 | 9 h | texte | n'ont pas commandé | Plus que 8 codes | le compteur |
| J+2 | 12 h | visuel | n'ont pas commandé | Dernier jour de la Vente Privée | l'offre seule, l'heure de fin |
| J+2 | 19 h | **texte fondateur** | actifs 90 j | Ce soir, minuit. Et merci. | la clôture et le merci |
| J+3 (Cyber Monday) | 9 h | visuel + SMS | actifs 90 j | Un dernier code, aujourd'hui seulement | un **nouveau** code, une journée |
| J+3 | 19 h | texte | n'ont pas commandé | Il vous reste 5 heures | la fin |
| J+4 → J+6 | 10 h | texte, visuel, texte | actifs 60 j | Presque tout est parti · Commandé aujourd'hui, livré avant Noël | fin de stock, le délai de Noël |

Les objets sont des propositions : les relire à voix haute (`copy.md`) et les ajuster à l'offre réelle.

## 7. Les SMS (si la marque a une base SMS avec consentement)

Une ligne : l'événement, le code ou le compteur, l'heure de fin, le lien, la mention STOP.
- J−7 : « <MARQUE> : notre Vente Privée ouvre le [date]. 200 places. Réservez la vôtre : [lien] STOP au [numéro] »
- J−2 : « Vente Privée <MARQUE> : les membres VIP entrent vendredi à 9 h, 2 h avant tout le monde. [lien] STOP au [numéro] »
- J, 9 h : « C'est ouvert. Votre code VIP : [CODE]. 100 codes seulement. [lien] STOP au [numéro] »
- J, 19 h : « Il reste 20 codes VIP. Fin dimanche minuit. [lien] STOP au [numéro] »
- Cyber Monday : « Un dernier code, aujourd'hui seulement : [CODE]. Fin à minuit. [lien] STOP au [numéro] »

À vérifier avec l'outil d'envoi avant de programmer : en France, pas de SMS commercial la nuit, le
dimanche ni les jours fériés (d'où l'absence de SMS le dimanche J+2).
Pour l'an prochain : collecter les numéros toute l'année avec un pop-up en deux étapes (l'e-mail, puis
le téléphone pour « rejoindre le club »).

## 8. Habiller le site (le jour J, pas avant)

Chaque visiteur, d'où qu'il vienne, doit tomber dans l'offre :
- barre d'annonce avec **compte à rebours** ;
- bandeau de l'offre sur la page d'accueil, sur les pages de collection, et à côté du bouton d'achat des
  fiches produit ;
- dans le panier : les **cadeaux qui se débloquent** par palier (barre de progression) et le code affiché,
  prêt à être appliqué ;
- les liens des emails appliquent le code tout seuls (`/discount/CODE?redirect=…`).
Tout cela se met en ligne à l'heure d'ouverture et se retire à la clôture.

## 9. Les règles d'envoi pendant un lancement

- Le jour J, **jamais un seul email** : au moins deux, ici trois. Les relances doublent le résultat.
- Chaque envoi **exclut les personnes qui ont commandé** depuis le début de l'événement.
- Les VIP reçoivent le premier envoi 2 heures avant les autres : c'est la promesse de l'inscription.
- Un email sur trois est en texte brut : dans un lancement, ils vendent souvent presque autant que les
  visuels.
- Segments : VIP · déjà clients · actifs 30, 60 ou 90 jours (`delivrabilite.md` ; le 90 jours est fait
  pour ce genre de lancement) · non-ouvreurs (renvoi avec un autre objet). Jamais la base entière.
- Smart Sending coupé sur les envois du jour J (sinon le 12 h et le 19 h sautent) ; le rétablir ensuite.
- Désinscription au-dessus de 0,5 % sur un envoi : retirer l'envoi de 12 h du lendemain.

## 10. La liste de préparation, dans l'ordre

1. L'offre, le nom de l'événement, les dates, le nombre de places et de codes (fondateur).
2. Le tableau des compteurs (§ 5).
3. Le code dans Shopify, avec sa fin et sa limite ; testé sur un vrai panier.
4. La liste VIP, le formulaire pleine page, la page VIP, l'email de confirmation.
5. Le pop-up, la barre d'annonce, le bandeau dans les flows.
6. La maquette grise de **tous** les envois (objet, aperçu, rôle, blocs, compteur), validée.
7. Les emails, construits et relus par lots : teasers, jour J, J+1, J+2, Cyber Monday, fin de stock.
8. Les segments, lus et comptés ; les campagnes en brouillon, chacune à sa date.
9. L'habillage du site, prêt à basculer à l'heure d'ouverture.
10. La programmation, campagne par campagne, sur accord écrit.

## 11. Ce qu'on mesure

Pendant les teasers : inscrits VIP par jour et taux d'inscription (thermomètre). Pendant le week-end :
chiffre d'affaires des VIP pendant leurs 2 heures d'avance contre le reste des actifs, rythme
d'utilisation du code, chiffre d'affaires par jour, clic des SMS, désinscriptions par envoi.

## 12. Le Nouvel An

Même machine, plus courte : liste VIP ouverte le 24/12, quatre teasers, lancement du 1er au 4 janvier,
nouveau code, mêmes relances. Dates dans `calendrier-fin-annee.md`.
