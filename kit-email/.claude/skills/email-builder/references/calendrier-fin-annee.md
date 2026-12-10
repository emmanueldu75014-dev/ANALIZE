# Calendrier type de fin d'année — d'octobre à mi-janvier

Proposition à valider par le fondateur (offres et dates). Les heures sont celles de Paris. Les dates
ci-dessous sont celles de la saison 2026-2027 ; pour une autre année, les recalculer avec les repères
du § 0.
Rythme de fond hors lancement : **2 campagnes par semaine** (une qui explique ou raconte, une qui
prouve ou qui vend), plus les flows. Chaque campagne part vers un segment d'actifs
(`delivrabilite.md`), jamais vers toute la base.

## 0. Les repères fixes

| Événement | Règle | 2026-2027 |
|---|---|---|
| Black Friday | le lendemain du 4e jeudi de novembre | ven. 27/11/2026 |
| Cyber Monday | le lundi suivant | lun. 30/11/2026 |
| Dernier jour pour être livré à Noël | 25/12 moins le délai de livraison de `MARQUE.md` moins une marge de 2 jours | à calculer |
| Noël | 25/12 | ven. 25/12/2026 |
| Nouvel An | 1er janvier | ven. 01/01/2027 |
| Soldes d'hiver | 2e mercredi de janvier, ou le 1er s'il tombe après le 12 (dates différentes dans quelques départements) | mer. 06/01/2027 |

## Octobre : remettre les fondations (de S−6 à S−4 avant le Black Friday)

| Semaine | Travail |
|---|---|
| S−6 | Onboarding fini (`MARQUE.md` validé). Segments d'actifs créés (`outils/segments.py`). Flow commande entamée (4 emails, bloc produit dynamique). Vérifier les doublons de flows. |
| S−5 | Flows navigation abandonnée et panier. Un seul code de bienvenue ; welcome refait. |
| S−4 | Flow après achat (merci, bien démarrer, avis). **Offre du Black Friday réglée avec le fondateur** (`offre-black-friday.md`), règlement du jeu s'il y en a un, page VIP et son email de confirmation. |

Campagnes d'octobre : continuer le rythme, en reprenant les angles qui ont déjà vendu chez la marque
(les lire dans Klaviyo : clic et chiffre d'affaires par destinataire), avec le bouton en haut.

## Novembre : le Black Friday (J = vendredi 27/11)

| Date | Envoi |
|---|---|
| mer. 11/11 et sam. 14/11 | campagnes habituelles |
| mar. 17/11 (J−10) | page VIP en ligne ; le pop-up et la barre du site basculent sur l'inscription VIP |
| mer. 18/11 (J−9) | teaser 1 (texte) : l'invitation privée |
| ven. 20/11 (J−7) | teaser 2 (visuel) + SMS : ce que les VIP auront |
| dim. 22/11 (J−5) | teaser 3 (texte) : le compteur |
| mar. 24/11 (J−3) | teaser 4 (visuel) : on dévoile l'offre, le compteur en grand |
| mer. 25/11 (J−2) | SMS : l'avance de 2 heures des VIP |
| jeu. 26/11 (J−1) | teaser 5 : 9 h (mot du fondateur) et 18 h (visuel) « c'est pour demain, 9 h » |
| **ven. 27/11 (J)** | 9 h visuel + SMS aux VIP · 11 h au reste des actifs · 12 h mot du fondateur · 19 h visuel + SMS |
| sam. 28/11 | 9 h texte · 12 h visuel · 19 h texte + SMS |
| dim. 29/11 | 9 h texte · 12 h visuel · 19 h texte (minuit) |
| **lun. 30/11** | Tirage du lot s'il y en a un · Cyber Monday : nouveau code, 9 h visuel + SMS, 19 h texte |
| mar. 1 → jeu. 3/12 | un envoi par jour : fin de stock, « livré avant Noël » |

Détail de chaque envoi et scénario des compteurs : `lancement-vip.md`.

## Décembre : le cadeau, puis le contenu

**Le dernier jour pour être livré avant Noël** se calcule avec le délai de livraison de `MARQUE.md`
(§ 0). Le fondateur fixe la date exacte ; elle devient le fil de la première moitié du mois, en barre
d'offre de chaque email. Les dates ci-dessous supposent un délai d'environ une semaine : les décaler
sinon.

| Date | Campagne |
|---|---|
| sam. 5/12 | Guide cadeau : 3 budgets, 3 produits, plusieurs catégories (« pour lui, pour elle, pour soi » ou par usage) |
| lun. 7/12 | « Plus que 2 jours pour être livré avant Noël » |
| mer. 9/12 | « Dernier jour pour Noël » (texte, court) |
| sam. 12/12 | Dans les coulisses : comment un produit est choisi, fabriqué ou contrôlé |
| mer. 16/12 | L'histoire d'un client (avec son accord) |
| sam. 19/12 | Un contenu utile lié au produit (entretien, usage, astuce), pas d'offre |
| mer. 23/12 | Le mot du fondateur : merci pour l'année |
| jeu. 24/12 | « Une surprise vous attend demain » : ouverture de la liste VIP du Nouvel An |

Si la marque propose une carte cadeau, elle sauve les retardataires après la date limite de livraison :
un envoi le 21/12 ou le 22/12.

## Nouvel An : même mécanique, plus courte (du 1er au 4 janvier)

Teasers : ven. 25/12 (texte), lun. 28/12 (visuel, compteur), mer. 30/12 (texte), jeu. 31/12 à 9 h (visuel
« dernières places avant demain ») et 12 h 30 (texte). Lancement du ven. 1er au lun. 4 janvier, 9 h / 12 h /
19 h, nouveau code, mêmes relances qu'au Black Friday.

## Janvier (du 5 au 15)

| Date | Campagne |
|---|---|
| mer. 6/01 | Ouverture des soldes d'hiver (le mot « soldes » ne s'emploie que pendant la période légale) |
| sam. 9/01 | « Nouvelle année » : les nouveautés |
| mar. 12/01 | **Crédit boutique personnel** : 9 h l'annonce (un montant et un code par client, expire à minuit), 19 h le rappel |
| ven. 15/01 | Un conseil d'usage ou d'entretien du produit |

## Ce qu'on mesure chaque lundi

Par envoi : reçus, clics, commandes, chiffre d'affaires par destinataire, désinscriptions, plaintes
(seuils dans `delivrabilite.md`). Par flow : clic et commandes par email. On garde ce qui clique, on
réécrit le reste. Repère de départ : le clic médian des campagnes de la marque sur les 90 derniers jours,
lu dans Klaviyo et noté dans `MARQUE.md`.
