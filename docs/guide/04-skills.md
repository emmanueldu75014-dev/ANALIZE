# 4. Les skills : les modes d'emploi de tes agents

Un **skill** est un dossier avec un fichier `SKILL.md` : une description (quand l'utiliser) et des instructions
(comment faire), parfois des fiches de référence et des scripts. Claude ne charge que les descriptions au départ, et
lit le skill en entier quand ta demande correspond. Tu peux aussi l'appeler toi-même en tapant `/nom-du-skill`.

## 4.1 Où ranger un skill

| Emplacement | Visible par | Pour quoi |
|---|---|---|
| `.claude/skills/<nom>/` **dans ton projet** (poussé sur GitHub) | tes sessions du projet **et les tâches cloud** | ✅ à privilégier |
| `~/.claude/skills/<nom>/` (dossier perso de ton ordinateur) | toutes tes sessions locales, **pas le cloud** | un outil perso, hors boutique |
| Skills de ton compte claude.ai (`claude.ai/customize/skills`) | claude.ai, sessions cloud, autres ordinateurs | un skill que tu veux partout |

## 4.2 Les skills du kit

### `email-builder` — construire tes emails Klaviyo
Il est déjà dans `kit-email/.claude/skills/email-builder/` si tu as suivi le chapitre 1. Tout est expliqué dans
`kit-email/LISEZ-MOI.md` : onboarding de ta marque, flows, campagnes, délivrabilité, Black Friday. Ton `CLAUDE.md`
dit déjà à tes agents de lire ce skill avant tout email. Laisse-le dans `kit-email/` : ses scripts cherchent la
marque et les outils à côté de lui (`kit-email/marque/`, `kit-email/outils/`).

### `llm-council` — faire relire un plan par ChatGPT et Gemini
Avant de te présenter un plan important, l'agent demande l'avis de deux autres IA, puis te présente une version
améliorée.

1. Copie `skills/llm-council/` du kit dans ton projet : `.claude/skills/llm-council/`.
2. Crée deux clés (chapitre 3.6) et ajoute-les à ton `.env` : `OPENAI_API_KEY` et `GEMINI_API_KEY`.
3. Utilisation : « Consulte le conseil avant de me proposer le plan. »

Règle : l'agent n'envoie aux autres IA qu'une **description anonyme** (jamais un nom de client, un chiffre de vente,
une marge, une clé).

### `pre-vol` — les vérifications avant de programmer
Déjà dans `.claude/skills/pre-vol/` (modèle du projet). L'agent le suit avant toute programmation : campagne, remise,
changement daté, tâche cloud. Adapte-le à tes propres erreurs passées : c'est le plus rentable des skills.

## 4.3 Les plugins (skills et connecteurs en paquet)

Dans une session, tape `/plugin` : onglets **Discover** (catalogue), **Marketplaces** (sources), **Installed**.
Dans l'app, tu peux aussi passer par **+** > **Add plugins**.

| Plugin | Ce qu'il apporte | Installation |
|---|---|---|
| **openseo** | skills SEO : audit, mots-clés, concurrents, regroupement de mots-clés, SEO local, visibilité dans les IA, rapports | `/plugin marketplace add every-app/open-seo` puis `/plugin install openseo@openseo` (compte OpenSEO, crédits) |
| **data** | skills d'analyse de données : analyser, construire un tableau de bord, graphiques, statistiques, vérifier une analyse | `/plugin` > **Discover**, cherche « data » |
| **playwright** | un navigateur automatisé pour tester ton site | `/plugin` > **Discover**, cherche « playwright » |

Au moment d'installer, Claude te demande la portée :
- **Install for you** : pour toi, dans tous tes projets ;
- **Install for all collaborators on this repository** : enregistré dans le projet (`.claude/settings.json`) ;
- **Install for you, in this repo only** : pour toi, dans ce projet.

Un plugin installé sur ton ordinateur ne suit **pas** tes tâches cloud : pour le cloud, ajoute-le aussi sur
`claude.ai/customize/plugins`.

## 4.4 Les skills prêts à l'emploi d'Anthropic

Anthropic fournit des skills tout faits : documents Word, PDF, PowerPoint, Excel, création de skills
(`skill-creator`), recherche approfondie, design… Tu les trouves dans claude.ai > **Customize** > **Skills**.
Active ceux dont tu as besoin.

## 4.5 Créer ton propre skill

Le plus simple : demande à Claude

> « Utilise le skill skill-creator pour créer un skill de projet `fiche-produit` qui écrit une fiche produit à notre
> manière : [tes règles]. Range-le dans .claude/skills/. »

Ce que Claude va produire :

```
.claude/skills/fiche-produit/
├── SKILL.md            ← description + instructions
├── references/         ← (facultatif) fiches longues, lues seulement si besoin
└── scripts/            ← (facultatif) scripts utilisés par le skill
```

```markdown
---
name: fiche-produit
description: Écrire ou réécrire une fiche produit de la boutique. À utiliser dès qu'on parle de description produit, de titre produit ou de fiche.
---

# Écrire une fiche produit

1. Lis la fiche actuelle en ligne avant d'écrire.
2. …
```

Conseils :
- **La description décide de tout** : écris quand utiliser le skill, avec les mots que tu emploies vraiment.
- Une règle = une phrase, avec le **pourquoi** (« parce que le 12/03… ») : Claude l'applique mieux.
- Chaque fois qu'un agent refait une erreur, ajoute la règle au skill concerné.
- Pour l'envoyer sur claude.ai : **Customize** > **Skills** > **+** > **Create skill** > **Upload a skill**, avec un
  ZIP qui contient **le dossier** du skill (pas le `SKILL.md` seul à la racine du ZIP). À l'import, seuls les champs
  `name`, `description`, `license`, `compatibility`, `metadata` et `allowed-tools` sont acceptés en tête de fichier.
