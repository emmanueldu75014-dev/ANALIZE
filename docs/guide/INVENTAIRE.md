# Inventaire : tous les connecteurs et skills du système

La liste complète de ce qu'utilise l'équipe d'agents décrite dans ce kit, avec où l'installer.
Le détail pas à pas est dans `guide/03-connecteurs.md` et `guide/04-skills.md`.

## Connecteurs claude.ai (marchent aussi dans les tâches cloud)
À ajouter dans claude.ai > **Customize** > **Connectors** > **Browse connectors**.

| Connecteur | Rôle dans l'équipe |
|---|---|
| Google Agenda | rappels de vérification, réunions avec les agents |
| Gmail | lire, résumer, préparer des brouillons |
| Google Drive | photos, vidéos, documents |
| Google Sheets | P&L, tableaux de suivi, compteurs |
| Figma | maquettes et références visuelles |
| Miro | tableaux blancs, schémas |
| Firecrawl | recherche web, lecture de pages |
| OpenSEO | SEO : mots-clés, positions, audits, Search Console, GA4 |
| Adspirer | pubs Meta, Google, TikTok ; GA4 ; Search Console |
| Shopify (officiel, facultatif) | questions rapides sur la boutique |
| Klaviyo (officiel, facultatif) | questions rapides sur les emails |

## Extensions de l'app de bureau (sessions locales seulement)
| Extension | Rôle |
|---|---|
| Microsoft Clarity | enregistrements de visites, cartes de chaleur, statistiques |
| Control Chrome | piloter ton Chrome |

## Fonctions intégrées à l'app
| Fonction | Rôle |
|---|---|
| Navigateur intégré | tester le site comme un client, lire des pages |
| Claude in Chrome (extension Chrome) | utiliser ton vrai Chrome, avec tes connexions |
| Contrôle de l'ordinateur | utiliser une application de ton ordinateur |
| Tâches programmées (locales et cloud) | agents qui se lancent seuls, y compris ordinateur éteint |
| Messages entre sessions | le Manager parle aux autres agents |
| Pages et documents partagés | rapports, pages de relecture Oui / Non |
| Remote Control | piloter une session depuis ton téléphone |

## Intégrations par clé API (scripts Python)
| Outil | Variable(s) | Script |
|---|---|---|
| Shopify (Admin API) | `SHOPIFY_STORE_DOMAIN`, `SHOPIFY_CLIENT_ID`, `SHOPIFY_CLIENT_SECRET` (ou `SHOPIFY_ACCESS_TOKEN`) | `kit-email/outils/shopify_gql.py` |
| Klaviyo | `KLAVIYO_PRIVATE_KEY` | `kit-email/outils/klaviyo_api.py` |
| kie.ai (images et vidéos IA) | `KIE_API_KEY` | `kit-email/outils/kie_api.py` |
| Trendtrack (veille concurrents) | `TRENDTRACK_API_KEY` | `kit-email/outils/trendtrack.py` |
| OpenAI + Google Gemini (conseil d'IA) | `OPENAI_API_KEY`, `GEMINI_API_KEY` | `.claude/skills/llm-council/scripts/query_llms.py` |
| Microsoft Clarity (export de données) | `CLARITY_API_TOKEN` | à faire écrire par l'agent Analyse (`outils/`) |
| Autres (avatars vidéo, Google Merchant Center…) | selon l'outil | à faire écrire par l'agent concerné, clé dans `.env` |

## Skills
| Skill | D'où | Rôle |
|---|---|---|
| `email-builder` | ce kit (`kits/kit-email-klaviyo/`) | construire flows et campagnes Klaviyo à la charte de la marque |
| `llm-council` | ce kit (`skills/llm-council/`) | faire relire un plan par ChatGPT et Gemini |
| `pre-vol` | ce kit (`modeles/projet/.claude/skills/`) | vérifications avant toute programmation |
| `openseo:*` (audit SEO, mots-clés, concurrents, regroupement de mots-clés, SEO local, visibilité dans les IA, recherche de liens, rapports, coach SEO) | plugin `openseo` | le travail de l'agent SEO |
| `data:*` (analyser, tableau de bord, graphiques, statistiques, explorer, vérifier une analyse, SQL) | plugin `data` | le travail des agents Analyse et Finances |
| `playwright` | plugin `playwright` | navigateur automatisé pour tester le site |
| Skills Anthropic : Word, PDF, PowerPoint, Excel, `skill-creator`, recherche approfondie, design, Google Workspace, ménage de la mémoire | claude.ai > Customize > Skills | documents, nouveaux skills, recherches |
| Commandes intégrées : `/schedule` (tâches cloud), `/memory`, `/plugin`, `/remote-control` | Claude Code | voir le guide |
