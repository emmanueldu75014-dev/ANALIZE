---
name: regle-taches-cloud-github
description: Une tâche cloud clone GitHub (branche main), pas mon ordinateur : pousser et vérifier avant de programmer
metadata:
  type: feedback
---

Une tâche programmée cloud repart d'une copie fraîche du dépôt GitHub à chaque lancement. Un script, une fiche de
mémoire ou un skill qui n'est que sur mon ordinateur n'existe pas pour elle.

**Why:** (exemple à remplacer) le JJ/MM, une tâche du matin a lancé l'ancienne version d'un script : la correction
de la veille n'avait pas été poussée.
**How to apply:** avant de créer ou modifier une tâche cloud, pousser, puis
`git fetch && git diff --stat origin/main -- <fichiers utilisés>` ; rien ne doit s'afficher. Les résultats des
tâches arrivent sur `main` : faire `git pull` avant de travailler en local. Voir aussi [[regle-brouillon-relecture]].
