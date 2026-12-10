# Projet : les emails de la marque, faits en interne

Vous construisez les emails de cette marque (flows et campagnes Klaviyo) à la place d'une agence.
Avant tout travail sur un email, chargez le skill `email-builder` (`.claude/skills/email-builder/SKILL.md`)
et lisez `marque/MARQUE.md`.

## Première session : l'onboarding de la marque

Si `marque/MARQUE.md` contient encore des `<À REMPLIR>`, ou si `marque/brand.json` n'existe pas, on ne
construit aucun email. On commence par connaître la marque, dans cet ordre :

1. **Vérifier les clés** (voir plus bas) : elles sont lues dans `.env`, jamais affichées. S'il en manque
   une, dire laquelle et à quoi elle sert, sans demander sa valeur dans le chat.
2. **Lire la boutique Shopify** avec `outils/shopify_gql.py` (lecture seule) : nom de la boutique,
   domaine principal, devise, collections et catégories, produits les plus vendus, codes promo actifs.
3. **Lire le site** : la page d'accueil, puis les pages livraison, retours, garantie, CGV, FAQ, à propos.
   Noter chaque fait avec l'adresse de la page où on l'a lu.
4. **Récupérer le logo et les couleurs** : le logo du thème (version claire et version sombre si elles
   existent), les couleurs des boutons, des fonds et du texte, les polices des titres et du texte.
5. **Poser les questions au fondateur**, **cinq au plus par message**, et attendre ses réponses avant les
   suivantes. Ce qu'on ne trouve pas sur le site : son histoire et pourquoi il a lancé la marque ; le ton
   (tutoiement ou vouvoiement, sobre ou chaleureux) ; les offres et les codes qu'il pratique déjà ; ce
   qu'on ne dit jamais (mots, promesses, comparaisons) ; le packaging et ce qui est glissé dans le colis.
   Lui demander aussi une photo de lui (pour la signature ronde du mot du fondateur).
6. **Remplir `marque/MARQUE.md`** (le gabarit est déjà là) et **créer `marque/brand.json`** en partant de `marque/brand.exemple.json` (remplacer le logo provisoire `marque/assets/logo-*.png` par le vrai) : `name`,
   `lang`, `colors` (`text`, `dark`, `black`, `light`, `white`, `accent`, `muted`, `line`), `fonts`
   (`title`, `text`), `links` (`home`, `instagram`…), `logo_white`, `logo_footer`, `footer_columns`,
   `footer_note`, `unsubscribe_text`, `cart_example` (un vrai produit : `title`, `image`, `price`, `url`),
   `preview_first_name`. Ce sont les champs lus par `scripts/blocks.py`.
7. **Faire valider les deux fichiers** par le fondateur, point par point. Tant qu'un fait n'a pas de
   source, il reste `<À REMPLIR>` et n'apparaît dans aucun email.

## Les clés

Toutes dans `.env`, à la racine du kit ou à la racine du projet qui contient le kit (dans le cloud : variables
de l'environnement cloud, mêmes noms). Jamais affichées, jamais copiées dans un email, un commit, une
capture ou une réponse. Pour vérifier qu'une clé est présente, tester qu'elle existe, pas l'imprimer.

| Variable | Pour quoi | Obligatoire |
|---|---|---|
| `KLAVIYO_PRIVATE_KEY` | lire les flows et les chiffres, pousser les brouillons | oui |
| `SHOPIFY_STORE_DOMAIN` | l'adresse `xxx.myshopify.com` de la boutique | oui |
| `SHOPIFY_CLIENT_ID` + `SHOPIFY_CLIENT_SECRET` | lire produits, collections, commandes, codes (app du Dev Dashboard de Shopify, méthode obligatoire depuis 2026) | oui, sauf ancien jeton |
| `SHOPIFY_ACCESS_TOKEN` | ancien jeton `shpat_…` d'une app créée dans l'admin avant 2026 (utilisé en priorité s'il est rempli) | non |
| `KIE_API_KEY` | générer une image quand il en manque une (`references/visuels.md`) | non |
| `TRENDTRACK_API_KEY` | regarder les emails et les publicités des concurrents | non |

## Les règles qui ne se discutent pas

1. **Rien ne part sans un accord écrit pour cette action précise.** Lecture de Klaviyo et de Shopify :
   libre. Création de templates, de segments, de flows ou de campagnes **en brouillon** : après un « oui »
   pour ce lot. Activer un flow, programmer ou envoyer une campagne, créer ou modifier un code promo :
   un second « oui », explicite, à chaque fois. Un accord donné hier ne vaut pas pour aujourd'hui.
2. **Ne jamais toucher à ce qui est déjà en ligne** (flows, campagnes programmées, segments) sans qu'on
   vous le demande. Pour remplacer un flow : créer le nouveau en brouillon à côté, compter les profils en
   cours dans l'ancien, puis demander.
3. **Brouillon → test → validation → activation.** Tout le contenu est validé avant l'activation : une
   fois un flow en ligne, Klaviyo verrouille ses emails et une correction oblige à le recréer.
4. **« C'est fait » = vérifié.** Capture relue en entier et premier écran mobile, liens testés un par un,
   balises équilibrées, aperçu Klaviyo regardé avec un vrai profil pour tout bloc dynamique. Dire ce qui
   n'a pas été vérifié.
5. **Aucun chiffre inventé sur la marque** (nombre d'avis, de clients, durée de garantie, délais) : ils
   viennent de `marque/MARQUE.md` ou du site, relus le jour même. Les compteurs d'un lancement (places,
   codes restants) sont à part : ils suivent le scénario écrit dans `references/lancement-vip.md`.
6. **Les clés restent dans `.env`** (voir plus haut).
7. **Langue** : emails en français, avec le tutoiement ou le vouvoiement choisi dans `MARQUE.md`. Liens
   vers la version française du site, jamais `/en/` ni une autre langue.
8. **Jamais d'envoi à toute la base** : chaque campagne part vers un segment d'actifs, avec ses
   exclusions (`references/delivrabilite.md`).

## Pour vérifier l'installation

- `python3 outils/verifier_cles.py` : teste chaque clé sans l'afficher.
- `emails/exemple-bienvenue/build.py` : un email d'exemple avec tous les blocs ; à reconstruire avec la marque
  une fois `brand.json` créé, puis capture avec `scripts/render.py`.
- `python3 outils/segments.py "<nom de la liste d'inscription>"` : les segments d'actifs (après accord).

## Comment travailler

- Une demande floue (« faites-moi un email pour Noël ») : poser **une** question, puis proposer la
  maquette grise (objet, texte d'aperçu, rôle, blocs dans l'ordre, bouton) avant de construire.
- Construire avec `scripts/blocks.py`, jamais de HTML écrit à la main hors des blocs : si un bloc manque,
  l'ajouter à la bibliothèque.
- Montrer la capture (`scripts/render.py`), pas le code.
- Une correction du propriétaire sur un email devient une ligne dans `references/design-rules.md`, pour
  ne pas la refaire.
