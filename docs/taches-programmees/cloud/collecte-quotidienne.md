# Tâche cloud « Collecte du matin » — exemple : statistiques Microsoft Clarity

**Pourquoi** : certaines API ne gardent que quelques jours de données (l'export de Clarity ne donne que les tout
derniers jours, avec un nombre d'appels limité par jour). Une collecte chaque matin, ordinateur éteint, garde tout
l'historique sur GitHub. Même principe pour n'importe quelle statistique quotidienne.

## Avant de la créer (dans une session sur ton ordinateur, avec l'agent Analyse)
1. « Écris outils/collecte_clarity.py : il lit CLARITY_API_TOKEN (sans jamais l'afficher), récupère les chiffres de
   la veille (par appareil et par page), les écrit dans data/clarity/AAAA-MM-JJ.json, et ne réécrit pas un jour déjà
   collecté. Teste-le une fois. »
2. Pousse sur GitHub, puis vérifie : `git fetch && git diff --stat origin/main -- outils/ requirements.txt`
   (rien ne doit s'afficher).
3. Dans ton environnement cloud : ajoute `CLARITY_API_TOKEN` dans **Environment variables**, et `www.clarity.ms`
   dans **Allowed domains**.

## Réglages de la tâche
- **Cloud** ; dépôt : le tien ; environnement : `boutique` ; modèle rapide (Sonnet).
- **Trigger** : Schedule, chaque jour à **7 h 07**.
- **Connectors** : aucun (retire-les tous).
- Teste avec **Run now**, puis lis le lancement dans **History**.

## Prompt

---

Tu es la collecte du matin de <Ma Boutique>. Tâche automatique : personne ne peut te répondre pendant la tâche.
1. Lis CLAUDE.md.
2. Lance : `python3 -m pip install -q -r requirements.txt`
3. Vérifie la clé SANS l'afficher : `test -n "$CLARITY_API_TOKEN" && echo "clé présente" || echo "CLÉ ABSENTE"`.
   Si elle est absente : arrête-toi et termine par « ÉCHEC : CLARITY_API_TOKEN absente de l'environnement cloud ».
4. Lance une seule fois : `python3 outils/collecte_clarity.py`
5. Enregistre : `git add data/clarity && git commit -m "Collecte Clarity du jour" && git push origin HEAD:main`.
   Si le push est refusé : `git pull --rebase origin main`, puis une seule nouvelle tentative de push.
   S'il n'y a rien à enregistrer (jour déjà collecté), ne commite rien.
6. Ne fais rien d'autre : aucun autre fichier, aucune écriture dans un outil en ligne, aucune autre commande git.
7. Termine par 3 lignes en français : le fichier écrit, le nombre de lignes de données, tout problème.
