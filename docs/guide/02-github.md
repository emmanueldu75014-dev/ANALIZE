# 2. GitHub : la copie en ligne de ton projet

Pourquoi GitHub :
- les **tâches cloud** repartent d'une copie fraîche de ton dépôt à chaque lancement : sans GitHub, pas d'agents
  qui travaillent ordinateur éteint ;
- c'est une **sauvegarde** de ton dossier ;
- chaque changement est **historisé** : tu sais qui a changé quoi, et tu peux revenir en arrière.

## 2.1 Créer ton compte

1. `https://github.com/signup` (gratuit).
2. Active la double authentification : photo de profil > **Settings** > **Password and authentication** >
   **Two-factor authentication**.

## 2.2 Créer un dépôt privé

1. `https://github.com/new`
2. **Repository name** : `ma-boutique-agents`.
3. Coche **Private**. Ne coche rien d'autre (ni README, ni .gitignore, ni licence) : le dépôt doit être vide.
4. **Create repository**. Note l'adresse : `https://github.com/<ton-compte>/ma-boutique-agents.git`

## 2.3 Connecter ton ordinateur à GitHub

Le plus simple passe par l'outil officiel `gh` :

- Mac : `brew install gh` (si tu as Homebrew), sinon `https://cli.github.com`.
- Windows : `winget install --id GitHub.cli`.

Puis :

```bash
gh auth login
```

Réponds : GitHub.com > HTTPS > **Yes** (authentifier git) > Login with a web browser. Tu peux aussi demander à
Claude de t'accompagner : « Aide-moi à connecter git à mon compte GitHub avec gh. »

## 2.4 Le `.gitignore` : ta ceinture de sécurité

Le `.gitignore` du kit fonctionne en **liste blanche** : tout est exclu par défaut, et seuls les dossiers listés
partent sur GitHub. Les fichiers de secrets (`.env`, clés, `settings.local.json`) sont exclus dans tous les cas.

```gitignore
/*                 # tout est exclu…
!/CLAUDE.md        # …sauf ce qui est listé
!/docs/
!/kit-email/
!/outils/
…
.env               # et les secrets, même s'ils sont dans un dossier autorisé
```

Si tu crées un nouveau dossier qui doit aller sur GitHub (ex. `creas/`), ajoute la ligne `!/creas/`.

## 2.5 Premier envoi

Demande à Claude :

> « Initialise git dans ce dossier avec la branche main, relie-le à
> https://github.com/<ton-compte>/ma-boutique-agents.git, montre-moi la liste des fichiers qui vont partir et
> vérifie que .env n'y est pas. Attends mon oui, puis fais le premier commit et pousse. »

Ou à la main, dans ton dossier :

```bash
git init -b main
git add .
git status
git commit -m "Premier commit : règles, mémoire, kit email"
git remote add origin https://github.com/<ton-compte>/ma-boutique-agents.git
git push -u origin main
```

Ensuite, ouvre ton dépôt sur github.com et vérifie que **`.env` n'y est pas**. S'il y est : chapitre 8,
« J'ai envoyé une clé sur GitHub ».

## 2.6 Relier GitHub à Claude (indispensable pour le cloud)

1. Va sur `https://claude.ai/code`. La première fois, l'accueil te propose de connecter GitHub : accepte. Cela
   installe l'**app GitHub de Claude** sur ton compte.
2. Quand GitHub demande à quels dépôts donner accès, choisis **Only select repositories** et ton dépôt
   `ma-boutique-agents`.
3. Variante pour ceux qui utilisent Claude Code dans le terminal : la commande `/web-setup` envoie ta connexion `gh`
   à ton compte Claude, sans installer l'app.

Sur un abonnement Team ou Enterprise, un propriétaire (Owner) de l'organisation doit d'abord autoriser ces méthodes.

> Si la connexion GitHub expire, tes tâches cloud sautent leurs lancements pendant 72 h, puis se désactivent.
> Reconnecte GitHub, puis réactive-les.

## 2.7 Au quotidien

- **Le matin, avant de travailler** : « fais un git pull ». Les tâches cloud poussent leurs résultats (données,
  rapports) sur GitHub pendant la nuit : il faut les récupérer avant de travailler en local.
- **Le soir, ou avant de créer une tâche cloud** : « pousse sur GitHub ».
- **Avant de programmer une tâche cloud**, vérifie que le cloud verra bien la même version que toi :

```bash
git fetch
git diff --stat origin/main -- outils/ docs/ requirements.txt
```

  Si rien ne s'affiche, c'est bon. Sinon, pousse d'abord.

## 2.8 (Optionnel) Protéger la branche principale

Par défaut, une tâche cloud pousse son travail sur une branche à part (`claude/…`), sauf si son prompt lui dit de
pousser sur `main`. Les modèles de ce kit poussent les données et rapports directement sur `main` (c'est ton dépôt
privé, c'est plus simple). Si tu préfères relire chaque changement avant qu'il arrive sur `main`, ajoute une règle
de protection de branche sur GitHub (Settings > Branches / Rules) et demande aux tâches d'ouvrir une demande de
fusion (pull request) au lieu de pousser.
