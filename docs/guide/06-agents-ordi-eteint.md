# 6. Des agents qui travaillent ordinateur éteint

## 6.1 La règle d'or : programmer dans l'outil d'abord

Pour toute action datée, dans cet ordre :

1. **L'outil sait programmer ? Programme dedans.** C'est le plus fiable : ça marche même si Claude et ton ordinateur
   sont éteints.
   - Shopify : remise ou code avec **date de début et date de fin** ;
   - Klaviyo : campagne **programmée** ;
   - thème : bandeau ou message **daté** (l'agent Boutique écrit à l'avance les dates d'affichage dans le thème) ;
   - pubs : date de fin sur la campagne.
2. **L'outil ne sait pas ? Une tâche programmée cloud.** Exemples : passer des flows en version « Black Friday » puis
   revenir, retirer un produit d'une collection à une date, mettre à jour une liste juste avant un envoi, collecter
   des statistiques chaque matin, écrire une analyse chaque lundi.
3. **Ça a besoin de ton ordinateur ?** (lire les conversations de tes agents, des fichiers qui ne sont pas sur
   GitHub) **Une tâche locale.**

Et dans tous les cas : un **rappel de vérification** dans ton agenda, après la bascule.

## 6.2 Tâche locale ou tâche cloud ?

| | Tâche **locale** | Tâche **cloud** |
|---|---|---|
| Où elle tourne | sur ton ordinateur, app ouverte | sur les serveurs d'Anthropic |
| Ordinateur éteint ou en veille | ne tourne pas (au réveil : un seul rattrapage, pour le dernier lancement manqué des 7 derniers jours) | tourne |
| Ce qu'elle voit | tes fichiers, ta mémoire, tes sessions | une copie fraîche de ton dépôt GitHub, à chaque lancement |
| Connecteurs claude.ai | oui | ceux que tu laisses cochés dans la tâche |
| Clés | `.env` | variables de l'environnement cloud |
| Fréquence minimum | 1 fois par heure | 1 fois par heure |
| Exemples | coach du soir, rapport du vendredi | collecte du matin, analyse du lundi, action datée |

## 6.3 Préparer le cloud (une seule fois)

### a) GitHub
Ton dépôt est poussé et relié à Claude (chapitre 2).

### b) L'environnement cloud
C'est la « machine type » de tes tâches : accès internet, clés, installation.

1. Va sur `https://claude.ai/code`. Sous la zone de saisie, clique le premier bouton (le sélecteur
   d'environnement) > **New environment**.
2. Nom : `boutique`.
3. **Network access** : **Limited**, coche **Allow package managers**, et dans **Allowed domains** mets les adresses
   des outils que tes scripts appellent, une par ligne :

```
*.myshopify.com
a.klaviyo.com
www.clarity.ms
api.kie.ai
api.openai.com
generativelanguage.googleapis.com
api.trendtrack.io
```

   (**Full** ouvre tout internet : plus simple, moins prudent. GitHub et tes connecteurs claude.ai passent dans
   tous les cas.)
4. **Environment variables** : colle **toi-même** tes clés, au format `.env`, avec **les mêmes noms** que dans ton
   `.env` :

```
KLAVIYO_PRIVATE_KEY=…
SHOPIFY_STORE_DOMAIN=ta-boutique.myshopify.com
SHOPIFY_CLIENT_ID=…
SHOPIFY_CLIENT_SECRET=…
CLARITY_API_TOKEN=…
```

5. **Setup script** (facultatif, accélère les lancements) :

```bash
#!/bin/bash
pip install requests certifi Pillow || true
```

6. **Add environment**.

À savoir :
- Les variables d'environnement sont lisibles par toute personne qui utilise l'environnement. Un environnement que
  tu crées est personnel : sur un compte individuel, c'est toi seul. Ne le partage pas.
- Plus sûr encore : les **Network secrets** (ligne **Network secrets** > **Add secret**). La clé n'entre jamais dans
  la machine cloud : le relais d'Anthropic l'ajoute lui-même aux requêtes vers les adresses que tu indiques. Ça ne
  marche que pour un script qui n'a pas besoin de lire la clé lui-même. Les scripts du kit lisent leurs clés dans
  les variables : garde les variables pour eux.
- Quand tu modifies une variable, les prochains lancements prennent la nouvelle valeur.

## 6.4 Créer une tâche cloud, pas à pas

1. Dans l'app : onglet **Code** > **Scheduled** (dans la barre de gauche, ou dans le menu **More**) > **New task**
   > **Cloud**. (Ou sur `https://claude.ai/code/routines` > **New task**.)
2. **Name** : par exemple « Collecte du matin ».
3. **Instructions** : colle le prompt (modèles dans `modeles/taches-programmees/cloud/`). Dans la même case, choisis :
   - le **modèle** : un modèle rapide (Sonnet) pour une tâche mécanique, le plus puissant (Opus) pour une analyse ;
   - le **dépôt** : `ma-boutique-agents` ;
   - l'**environnement** : `boutique`.
4. **Trigger** (déclencheur) > **Schedule** :
   - une fréquence toute prête (chaque jour, chaque semaine…) se règle **à ton heure locale** ;
   - évite l'heure pile : un lancement à 7 h 00 peut partir quelques minutes en retard ; choisis **7 h 07** ;
   - une expression « cron » personnalisée (**Custom**, dans la fenêtre de modification) s'écrit en **heure UTC**
     (la France est à UTC+1 en hiver, UTC+2 en été), sauf si tu la commences par `CRON_TZ=Europe/Paris` ;
   - une action unique : **Once** (ou **One-time**), avec la date et l'heure. Après son lancement, la tâche se
     désactive toute seule (« Completed »).
5. **Connectors** : tous tes connecteurs sont cochés par défaut. **Retire tous ceux dont la tâche n'a pas besoin.**
6. **Create**.
7. Teste avec **Run now** (sauf pour une action datée : voir 6.7), puis ouvre le lancement dans **History** : il
   s'ouvre comme une session normale, où tu lis tout ce que Claude a fait.

Tu peux aussi le demander à un agent : « Crée une tâche programmée cloud "Analyse du lundi", chaque lundi à 8 h 07,
sur mon dépôt, environnement boutique, sans connecteur, avec le prompt de
modeles/taches-programmees/cloud/analyse-hebdo.md. » (commande `/schedule`).

## 6.5 Le prompt d'une tâche cloud

Une tâche cloud repart de zéro à chaque lancement : elle ne connaît ni tes conversations ni ta mémoire locale, et
**personne ne peut lui répondre** pendant qu'elle tourne. Son prompt doit donc tout dire :

```
Tu es <rôle> de <Ma Boutique>. Tâche automatique : personne ne peut te répondre pendant la tâche.
1. Lis CLAUDE.md et <le document de règles de la tâche>.
2. python3 -m pip install -q -r requirements.txt
3. Vérifie la clé SANS l'afficher : test -n "$NOM_DE_LA_CLE" && echo "clé présente" || echo "CLÉ ABSENTE".
   Si elle est absente : arrête-toi et termine par « ÉCHEC : NOM_DE_LA_CLE absente ».
4. Lance une seule fois : python3 outils/<script>.py
5. Enregistre : git add <fichiers> && git commit -m "<message>" && git push origin HEAD:main
   Si le push est refusé : git pull --rebase origin main, puis une seule nouvelle tentative.
6. Ne fais rien d'autre : aucun autre fichier, aucune écriture dans un outil en ligne.
7. Termine par un compte rendu de 3 lignes en français : ce qui a été fait, le résultat, tout problème.
```

Les points qui comptent :
- **Pousser sur `main` explicitement** : sans cette consigne, la tâche pousse sur une branche à part (`claude/…`)
  que personne ne lit.
- **Un seul lancement du script, puis s'arrêter** : pas d'initiative.
- **Ton accord se donne avant.** Le prompt d'une tâche n'est pas un « oui » de ta part pendant qu'elle tourne. Pour
  une tâche qui écrit en ligne (Klaviyo, Shopify…), tu donnes ton « oui » à l'agent qui prépare la tâche, et la
  tâche fait exactement ce que tu as validé, rien de plus.
- Les tâches cloud tournent en mode « auto » : si une action est bloquée plusieurs fois, la tâche s'arrête et attend
  une réponse. Ouvre le lancement pour répondre, puis corrige le prompt.

## 6.6 La check-list avant de programmer une tâche cloud

- [ ] Le script a été testé sur ton ordinateur.
- [ ] Il est sur GitHub : `git fetch && git diff --stat origin/main -- outils/ requirements.txt` n'affiche rien.
- [ ] Les noms des clés sont identiques dans `.env` et dans l'environnement cloud.
- [ ] Les adresses des outils sont autorisées dans l'environnement (**Allowed domains**).
- [ ] Seuls les connecteurs utiles sont cochés.
- [ ] Le script peut tourner deux fois sans faire l'action deux fois.
- [ ] Ton « oui » écrit existe pour cette action, si elle écrit en ligne.
- [ ] Un rappel de vérification est dans ton agenda.
- [ ] La tâche est notée dans `docs/agents/registre.md`.

## 6.7 Les actions datées : l'action + un 2e passage de sécurité

Pour une bascule importante (une nuit de Black Friday, la fin d'une promo dans un outil sans dates…) :

| Tâche | Déclencheur | Rôle |
|---|---|---|
| « Bascule Noël — action » | **Once**, le JJ/MM à **0 h 10** | fait l'action, relit le résultat |
| « Bascule Noël — 2e passage » | **Once**, le JJ/MM à **0 h 40** | relit l'état en ligne ; refait l'action **seulement** si elle n'est pas faite |
| Rappel dans ton agenda | le JJ/MM à 9 h, 1 h | « Vérifier la bascule de Noël » |

- **Ne fais jamais « Run now » sur la vraie tâche** : elle ferait l'action tout de suite. Teste le script sur ton
  ordinateur avec son option d'essai (`--essai` : il montre ce qu'il ferait, sans rien changer), ou crée une copie
  de la tâche qui lance le script avec `--essai`.
- Modèle complet : `modeles/taches-programmees/cloud/action-datee.md`.

## 6.8 Suivre tes tâches

- Sur la page d'une tâche : **History** (chaque lancement), l'interrupteur marche/arrêt, **Edit**, **Delete**.
- **« Succeeded » ne veut pas dire « travail réussi »** : ça veut dire que la session s'est terminée normalement.
  Ouvre le lancement et lis son compte rendu.
- Le **rapport du vendredi** liste ce qui a tourné dans la semaine et ce qui a échoué.
- Si la connexion GitHub expire, les lancements sont sautés pendant 72 h, puis la tâche se désactive.
- Les tâches consomment ton quota d'utilisation. Limites horaires : 100 lancements programmés par heure pour ton
  compte ; « Run now » limité à 30 par heure et par tâche. Si ton abonnement est en pause, tes tâches aussi.

## 6.9 Les tâches locales (coach du soir, rapport du vendredi)

1. Onglet **Code** > **Scheduled** > **New task** > **Local** (ou **Advanced settings** > **General** > « Only on this
   computer »).
2. Dossier : ton dossier de projet. Fréquence : **Daily** 19:00 pour le coach, **Weekly** vendredi 8:00 pour le
   rapport.
3. Colle le prompt (`modeles/taches-programmees/locales/`).
4. Réglages de l'app : **Keep computer awake**, et laisse l'app ouverte.
5. Regarde le premier lancement : s'il s'arrête sur une demande de permission pour une commande de lecture, réponds
   « Yes, and don't ask again ».

Pourquoi en local : le coach et le rapport lisent les conversations de tes agents, qui sont sur ton ordinateur.
