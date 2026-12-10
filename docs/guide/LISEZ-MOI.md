# Le guide, et où sont les choses dans ce dépôt

Ce dossier est la documentation à lire. Le reste du dépôt est ton **dossier de travail** : il est déjà monté,
tu n'as plus à copier de modèle.

## À lire dans l'ordre

| Étape | Fichier | Ce que tu obtiens |
|---|---|---|
| 0 | `00-comment-ca-marche.md` | Le schéma d'ensemble, en 5 minutes |
| 1 | `01-installer-claude.md` | Claude installé, ton dossier de projet, Python et git |
| 2 | `02-github.md` | Ton dépôt privé GitHub, relié à Claude |
| 3 | `03-connecteurs.md` | Shopify, Klaviyo, Google, SEO, pubs… branchés |
| 4 | `04-skills.md` | Les skills installés (emails, conseil d'IA, SEO, données…) |
| 5 | `05-creer-tes-agents.md` | Tes agents, ton Manager, la mémoire commune |
| 6 | `06-agents-ordi-eteint.md` | Des tâches qui tournent dans le cloud, ordinateur éteint |
| 7 | `07-regles-de-securite.md` | Les règles qui évitent les catastrophes |
| 8 | `08-depannage.md` | Les problèmes fréquents et leur solution |
| ✓ | `09-checklist.md` | La liste à cocher, du début à la fin |
| — | `INVENTAIRE.md` | Tous les connecteurs, extensions, clés et skills sur une page |

## Les chemins ont changé : la correspondance

Le guide a été écrit pour l'archive du kit. Ici, le modèle de projet est **déjà déplié à la racine**.
Quand un chapitre parle d'un dossier du kit, lis la colonne de droite.

| Le guide dit | Dans ce dépôt |
|---|---|
| `modeles/projet/` (à copier) | **déjà à la racine** : `CLAUDE.md`, `.gitignore`, `.env.exemple`, `requirements.txt`, `docs/`, `outils/`, `data/`, `.claude/skills/pre-vol/` |
| `kits/kit-email-klaviyo/` | `kit-email/` |
| `skills/llm-council/` | `.claude/skills/llm-council/` |
| `modeles/taches-programmees/` | `docs/taches-programmees/` |
| `guide/` | `docs/guide/` (ce dossier) |

`LISEZ-MOI-kit-original.md` est le fichier d'accueil de l'archive, gardé tel quel pour mémoire.
Ses chemins sont ceux de l'archive, pas ceux de ce dépôt.

## Ce qui reste à faire de ta main

1. **`CLAUDE.md`** : remplacer `<Ma Boutique>`, `<Prénom>`, `<ma-boutique.com>` et la section
   « Ma boutique en bref » (`<À REMPLIR>`). C'est le fichier que Claude lit au début de chaque session :
   tant qu'il est vide, les agents travaillent à l'aveugle.
2. **`.env`** : dupliquer `.env.exemple` en `.env` à la racine et y coller tes clés. Le `.env` ne part
   jamais sur GitHub (il est exclu). Vérification : `python3 kit-email/outils/verifier_cles.py`.
3. **`kit-email/marque/`** : remplacer `brand.exemple.json` par ton `brand.json`, tes logos et tes photos
   (voir `kit-email/LISEZ-MOI.md`).
4. **`docs/agents/registre.md`** : mettre les dates au fur et à mesure que tu crées les agents.
5. Les connecteurs et les skills s'installent **dans l'app**, pas dans ce dépôt : chapitres 3 et 4.

## Détail utile

Les rendus d'emails (`kit-email/emails/**/*.png` et `*.html`) sont volontairement exclus de GitHub :
ils se régénèrent avec le script de l'email, par exemple
`python3 kit-email/emails/exemple-bienvenue/build.py`.
