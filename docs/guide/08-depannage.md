# 8. Dépannage

## Tâches cloud

| Ce que tu vois | La cause la plus fréquente | Ce qu'il faut faire |
|---|---|---|
| « Succeeded » mais rien n'a changé | le statut dit seulement que la session s'est terminée | ouvre le lancement dans **History** et lis le compte rendu |
| « CLÉ ABSENTE » | nom différent entre `.env` et l'environnement cloud, ou clé oubliée | corrige le nom dans **Environment variables** ; le lancement suivant prend la nouvelle valeur |
| Erreur `403`, `ENOTFOUND` ou « blocked » sur une API | l'adresse de l'outil n'est pas autorisée | ajoute-la dans **Allowed domains** (ex. `a.klaviyo.com`), ou passe en **Full** |
| Le script est introuvable ou ancien | tu ne l'as pas poussé : la tâche clone GitHub, pas ton ordinateur | pousse, puis `git fetch && git diff --stat origin/main` ne doit rien afficher |
| Les résultats sont sur une branche `claude/…` | le prompt ne dit pas de pousser sur `main` | ajoute `git push origin HEAD:main` au prompt |
| « push rejected » | une autre tâche a poussé entre-temps | le prompt doit prévoir `git pull --rebase origin main` puis une nouvelle tentative |
| La tâche ne connaît pas un skill | il est dans ton dossier perso `~/.claude/skills/` | range-le dans `.claude/skills/` du projet et pousse, ou ajoute-le à ton compte claude.ai |
| La tâche ne voit pas un serveur MCP | il a été ajouté en local avec `claude mcp add` | ajoute-le en connecteur claude.ai, ou avec `--scope project` (fichier `.mcp.json` poussé) |
| La tâche ignore une décision récente | la mémoire est sur ton ordinateur | la copie dans `docs/memoire/` doit être à jour et poussée |
| La tâche attend une réponse | une action a été bloquée plusieurs fois | ouvre le lancement, réponds, puis précise le prompt |
| La tâche est désactivée toute seule | connexion GitHub expirée depuis plus de 72 h, ou tâche unique déjà lancée | reconnecte GitHub sur claude.ai/code puis réactive ; une tâche **Once** se désactive après son lancement, c'est normal |
| Lancée une heure trop tôt ou trop tard | cron écrit en UTC, ou changement d'heure été/hiver | utilise une fréquence toute prête (heure locale) ou `CRON_TZ=Europe/Paris` |
| Lancements refusés | quota d'utilisation atteint | `claude.ai/settings/usage` |

## Tâches locales

| Ce que tu vois | Cause | Solution |
|---|---|---|
| Le coach du soir n'a pas tourné | app fermée ou ordinateur en veille à 19 h | il rattrape un lancement à la réouverture ; active **Keep computer awake** |
| La tâche reste bloquée | elle attend une permission | réponds, et autorise une fois pour toutes les commandes de **lecture** qu'elle utilise |

## Shopify, Klaviyo et les clés

| Ce que tu vois | Cause | Solution |
|---|---|---|
| `shop_not_permitted` | l'app du Dev Dashboard et la boutique ne sont pas dans la même organisation | vérifie l'organisation dans le Dev Dashboard ; recrée l'app depuis le compte propriétaire (chapitre 3.4) |
| `app_not_installed` | l'app n'est pas installée sur la boutique | installe-la depuis le Dev Dashboard |
| `application_cannot_be_found` | mauvais Client ID | recopie-le depuis les Settings de l'app |
| `Invalid API key or access token` | jeton expiré ou faux | refais `python3 kit-email/outils/verifier_cles.py` ; recrée la clé si besoin |
| Accès refusé à une donnée (commandes, clients, thème) | le scope n'est pas coché dans la version de l'app | nouvelle version de l'app avec le scope, puis accepte le changement sur la boutique |
| Klaviyo `401` / `403` | clé fausse ou en lecture seule | nouvelle clé privée avec le bon accès |

## « J'ai envoyé une clé sur GitHub »

1. **D'abord** : supprime la clé dans l'outil (Shopify, Klaviyo…) et crées-en une nouvelle. C'est la seule protection
   réelle : la clé reste lisible dans l'historique de GitHub même après avoir supprimé le fichier.
2. Mets la nouvelle clé dans `.env` et dans l'environnement cloud.
3. Demande à Claude : « Retire .env du suivi git (git rm --cached .env), vérifie que .gitignore l'exclut, et pousse. »
4. Garde ton dépôt **privé**.

## Les agents

| Ce que tu vois | Solution |
|---|---|
| Un agent refait la même erreur | demande-lui d'enregistrer la correction en mémoire **avec le pourquoi**, et ajoute une consigne si les autres agents peuvent la faire |
| Deux agents se contredisent ou s'écrasent | un seul agent écrit par domaine ; le Manager tranche et note la règle |
| L'agent dit « c'est fait » et ce n'est pas fait | rappelle la règle « c'est fait = vérifié en ligne » ; le Manager relit après chaque annonce importante |
| La session devient lente ou confuse | « Résume ce qu'il faut savoir pour continuer », puis nouvelle session avec ce résumé |
| L'agent invente un chiffre | il doit citer sa source ; sinon le chiffre disparaît. Ajoute la règle à sa fiche |
| L'agent te demande une clé dans le chat | ne la donne jamais : colle-la toi-même dans `.env` |
| Un bouton du guide n'existe pas chez toi | les menus changent : cherche le mot le plus proche, ou demande « où se trouve … dans l'app ? » |
