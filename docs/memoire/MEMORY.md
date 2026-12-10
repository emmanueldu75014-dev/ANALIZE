# Mémoire — index

Copie de la mémoire des agents, lue par les tâches cloud. Une ligne par fiche :
`- [Titre](fichier.md) — ce qu'elle contient, en quelques mots`.
Claude charge le début de cet index à chaque session (200 lignes au plus) : garde chaque ligne courte, le détail va
dans la fiche. Les règles permanentes commencent par « RÈGLE ».

- [RÈGLE brouillon → relecture → programmation](regle-brouillon-relecture.md) — rien ne part sans mon « oui » écrit dans la conversation de l'agent qui agit
- [RÈGLE tâches cloud = GitHub](regle-taches-cloud-github.md) — une tâche cloud ne voit que ce qui est poussé sur main : vérifier avant de programmer
