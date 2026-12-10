# Kit « Agents Claude pour ta boutique » — de A à Z

Ce kit t'apprend à monter une équipe d'agents Claude qui travaille pour ta boutique en ligne :
un agent par métier (boutique, emails, pubs, SEO, analyse, finances), un Manager qui les coordonne,
une mémoire commune, et des tâches qui tournent **même quand ton ordinateur est éteint**.

Il n'y a dans ce kit aucune clé, aucun mot de passe et aucune donnée de boutique : tu mettras les tiens,
chez toi, aux endroits indiqués.

## Par où commencer

Suis le dossier `guide/` dans l'ordre. Compte une demi-journée pour les étapes 1 à 4, puis environ une heure
par agent. La liste à cocher (`guide/09-checklist.md`) te dit à tout moment où tu en es.

| Étape | Fichier | Ce que tu obtiens |
|---|---|---|
| 0 | `guide/00-comment-ca-marche.md` | Le schéma d'ensemble, en 5 minutes |
| 1 | `guide/01-installer-claude.md` | Claude installé, ton dossier de projet, Python et git |
| 2 | `guide/02-github.md` | Ton dépôt privé GitHub, relié à Claude |
| 3 | `guide/03-connecteurs.md` | Shopify, Klaviyo, Google, SEO, pubs… branchés |
| 4 | `guide/04-skills.md` | Les skills installés (emails, conseil d'IA, SEO, données…) |
| 5 | `guide/05-creer-tes-agents.md` | Tes agents, ton Manager, la mémoire commune |
| 6 | `guide/06-agents-ordi-eteint.md` | Des tâches qui tournent dans le cloud, ordinateur éteint |
| 7 | `guide/07-regles-de-securite.md` | Les règles qui évitent les catastrophes |
| 8 | `guide/08-depannage.md` | Les problèmes fréquents et leur solution |
| ✓ | `guide/09-checklist.md` | La liste à cocher, du début à la fin |

## Ce qu'il y a dans le kit

| Dossier | Contenu |
|---|---|
| `INVENTAIRE.md` | La liste complète des connecteurs, extensions, clés et skills du système, sur une page. |
| `guide/` | Le pas à pas, dans l'ordre. |
| `modeles/projet/` | Le squelette de ton dossier de projet, à copier tel quel : `CLAUDE.md` (tes règles), `.gitignore`, `.env.exemple`, la mémoire, les consignes, le registre, les fiches de poste des 7 agents, un skill d'exemple (`pre-vol`). |
| `modeles/taches-programmees/` | Les prompts prêts à coller : coach du soir, rapport du vendredi (sur ton ordinateur) ; collecte quotidienne, analyse de la semaine, action datée avec 2e passage de sécurité (dans le cloud). |
| `skills/llm-council/` | Un skill qui fait relire un plan par ChatGPT et Gemini avant de te le présenter. |
| `kits/kit-email-klaviyo/` | Le kit email complet : skill `email-builder`, outils Shopify et Klaviyo, marque d'exemple, email d'exemple. Il a son propre `LISEZ-MOI.md`. |

## Les mots à connaître

- **Session** : une conversation avec Claude dans l'onglet **Code** de l'app. Un agent = une session qui a un rôle.
- **Dossier de projet** : le dossier de ton ordinateur où tous tes agents travaillent (règles, mémoire, scripts).
- **CLAUDE.md** : le fichier de règles que Claude lit au début de chaque session du projet.
- **Mémoire** : des petites fiches que Claude écrit pour se souvenir de tes décisions d'une session à l'autre.
- **Connecteur** : un branchement entre Claude et un outil (Google Agenda, Shopify, Klaviyo…).
- **Skill** : un mode d'emploi que Claude charge quand il en a besoin (ex. « comment construire un email »).
- **Dépôt GitHub** : la copie en ligne de ton dossier de projet. Les agents du cloud travaillent sur cette copie.
- **Tâche programmée** : un agent qui se lance tout seul à une heure fixe. **Locale** : sur ton ordinateur (allumé).
  **Cloud** : sur les serveurs d'Anthropic, ordinateur éteint.
- **Clé API** : un mot de passe pour les scripts. Elle ne va jamais sur GitHub ni dans un message à Claude.

## Ce que ça coûte

- Un abonnement Claude **Pro, Max ou Ultra**. Les agents et les tâches cloud consomment le même quota d'utilisation
  que tes conversations : suis-le sur `claude.ai/settings/usage`. Commence en Pro, passe au-dessus si tu bloques.
- **GitHub** : gratuit pour un dépôt privé.
- Certains outils branchés sont payants ou fonctionnent avec des crédits (OpenSEO, kie.ai, Adspirer, HeyGen,
  Trendtrack, les clés OpenAI et Gemini du conseil d'IA) : regarde leurs tarifs avant de les activer.

## À savoir

- Infos vérifiées le 10/12/2026 dans les documentations officielles (code.claude.com, support.claude.com,
  shopify.dev). Les tâches programmées cloud sont encore en « research preview » chez Anthropic : elles marchent,
  mais les écrans évoluent.
- Les menus changent souvent. Si un bouton porte un autre nom chez toi, cherche le mot le plus proche, ou demande
  à Claude : « Où se trouve … dans l'app ? ».
- Le kit est volontairement neutre : remplace chaque `<À REMPLIR>`, `<Ma Boutique>` et `<Prénom>` par tes infos.
