# 1. Installer Claude et préparer ton dossier de projet

## 1.1 L'abonnement

- Il te faut un abonnement **Pro, Max ou Ultra** sur claude.ai (Team et Enterprise sont gérés par ton entreprise).
- Tes conversations, tes agents et tes tâches cloud puisent dans **le même quota** (limite sur 5 heures et limite
  hebdomadaire). Suis ta consommation sur `claude.ai/settings/usage`.

## 1.2 L'application de bureau

1. Télécharge l'app :
   - Mac : `https://claude.ai/claude-code/desktop-download?platform=mac`
   - Windows : `https://claude.ai/claude-code/desktop-download?platform=win`
   - Linux (bêta) : `https://code.claude.com/docs/en/desktop-linux`
2. Installe-la, ouvre-la, connecte-toi avec ton compte Claude.
3. Clique sur l'onglet **Code** en haut. C'est là que vivent tes agents.

## 1.3 Ton dossier de projet

1. Crée un dossier, par exemple `Documents/ma-boutique-agents`.
2. Copie dedans **tout le contenu** de `modeles/projet/` de ce kit, fichiers cachés compris (`.gitignore`,
   `.env.exemple`, `.claude/`). Les fichiers qui commencent par un point sont cachés :
   - Mac (Finder) : `Cmd + Maj + .` pour les afficher ;
   - Windows (Explorateur) : Affichage > Afficher > Éléments masqués.
3. Copie aussi `kits/kit-email-klaviyo/` dans ton dossier, et renomme-le `kit-email`.
4. Duplique `.env.exemple` et renomme la copie `.env` : c'est là que tu colleras tes clés (chapitre 3).
   Ce fichier ne quitte jamais ton ordinateur.

Tu obtiens :

```
ma-boutique-agents/
├── CLAUDE.md              ← tes règles (à personnaliser, chapitre 5)
├── .env                   ← tes clés (jamais sur GitHub)
├── .env.exemple           ← la liste des clés, sans valeurs
├── .gitignore             ← ce qui ne va jamais sur GitHub
├── requirements.txt       ← les bibliothèques Python des scripts
├── .claude/skills/pre-vol/  ← un skill d'exemple
├── docs/
│   ├── memoire/           ← la copie de la mémoire (lue par le cloud)
│   ├── coaching/          ← consignes du coach et journal du soir
│   ├── agents/            ← registre + fiches de poste des agents
│   └── rapports/          ← rapports de la semaine
├── kit-email/             ← le kit email (skill, outils Shopify/Klaviyo, marque)
├── outils/                ← tes scripts maison (les agents les écriront)
└── data/                  ← les données collectées
```

## 1.4 Ouvrir le dossier dans Claude

1. Onglet **Code** > **+ New** (ou `Cmd + N` sur Mac, `Ctrl + N` sur Windows).
2. Avant ton premier message, la ligne sous la zone de saisie permet de choisir :
   - l'environnement : **Local** (ton ordinateur) ;
   - le **dossier** : choisis `ma-boutique-agents` ;
   - le **mode de permission** (voir 1.6) ;
   - le **modèle** (voir 1.7).
3. Pour renommer une session (ex. « Agent Boutique »), clique sur son titre en haut.

## 1.5 Python et git

Les agents utilisent de petits scripts Python, et git pour envoyer ton dossier sur GitHub. Le plus simple :
écris dans ta première session

> « Vérifie si Python 3, pip et git sont installés sur mon ordinateur. S'il manque quelque chose, explique-moi
> comment l'installer, étape par étape. Ne lance aucune installation sans me demander. »

À la main :

- **Mac** : ouvre le Terminal, tape `python3 --version` puis `git --version`. S'il manque git, macOS propose
  d'installer les outils de développement : accepte. Python : `https://www.python.org/downloads/`.
- **Windows** : Python sur `https://www.python.org/downloads/` (coche « Add python.exe to PATH » pendant
  l'installation), git sur `https://git-scm.com/download/win`.

Puis, dans ton dossier de projet :

```bash
python3 -m pip install -r requirements.txt
```

(Sous Windows : `py -m pip install -r requirements.txt`.)

## 1.6 Les modes de permission

| Mode (dans l'app) | Ce que fait Claude | Quand l'utiliser |
|---|---|---|
| **Manual** | demande avant chaque modification et chaque commande | ta première semaine |
| **Accept edits** | modifie les fichiers seul, demande avant les commandes | ensuite, au quotidien |
| **Plan** | réfléchit et propose un plan, sans rien toucher | avant un gros chantier |
| **Auto** | un contrôle automatique décide à ta place ce qui est sûr | quand tu maîtrises bien |
| **Bypass permissions** | ne demande plus rien | **jamais** sur ton ordinateur |

- Quand Claude demande une permission, « **Yes, and don't ask again** » l'enregistre pour toujours dans
  `.claude/settings.local.json` (ce fichier ne va jamais sur GitHub). Ne le fais que pour des commandes de lecture
  (`git status`, le vérificateur de clés…), jamais pour une suppression ou un envoi en ligne.
- Même en mode Auto, tes règles de `CLAUDE.md` s'appliquent : rien ne part sans ton « oui » écrit.

## 1.7 Le modèle

- Le plus puissant (Opus) pour le Manager, les analyses et les décisions délicates.
- Un modèle plus rapide (Sonnet) pour les tâches répétitives : il consomme moins de quota.

## 1.8 Options utiles

- **Garder l'ordinateur éveillé** (pour les tâches locales) : Réglages de l'app > Desktop app (ou This computer >
  System) > **Keep computer awake**. Attention : fermer le capot d'un portable le met en veille quand même.
- **Piloter tes agents depuis ton téléphone** : dans une session, tape `/remote-control` (ou `/rc`), puis ouvre la
  session depuis `claude.ai/code` ou l'app Claude iOS/Android. Ton ordinateur doit rester allumé.
- **Navigateur** : l'app a un navigateur intégré, séparé de ton Chrome, que Claude utilise pour tester ton site comme
  un client. Si tu veux que Claude utilise ton vrai Chrome (avec tes connexions), installe l'extension
  « Claude in Chrome » : `https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn`
  (même compte Claude que l'app).

## 1.9 Premier test

Dans ta session, écris :

> « Lis CLAUDE.md et résume-moi mes règles en 5 lignes. »

Si Claude te les ressort, ton dossier est bien en place. Passe au chapitre 2.
