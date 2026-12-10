# Tâche cloud « Analyse du lundi »

**Pourquoi** : chaque lundi matin, un rapport clair sur la semaine écoulée, écrit pendant que tu dors, à partir des
données collectées chaque jour (voir `collecte-quotidienne.md`).

## Avant de la créer
1. La collecte du matin tourne depuis au moins une semaine (sinon l'analyse n'a rien à lire).
2. `docs/agents/fiches/analyse.md` est à jour (ce que tu veux savoir, ce que tu as déjà refusé).
3. Tout est poussé sur GitHub.

## Réglages de la tâche
- **Cloud** ; dépôt : le tien ; environnement : `boutique` ; modèle le plus puissant (Opus).
- **Trigger** : Schedule, chaque lundi à **8 h 07**.
- **Connectors** : aucun (ou Google Drive si tu veux une copie du rapport dans Drive).

## Prompt

---

Tu es l'agent Analyse de <Ma Boutique>. Tâche automatique : personne ne peut te répondre pendant la tâche.
1. Lis CLAUDE.md, docs/memoire/MEMORY.md, docs/coaching/consignes.md et docs/agents/fiches/analyse.md, en particulier
   ce que <Prénom> a déjà refusé (ne le repropose pas).
2. Lis les fichiers de data/clarity/ des 7 derniers jours et des 7 jours d'avant (pour comparer).
3. Trouve au plus 5 constats, triés par argent en jeu. Chaque constat : le chiffre (avec le nombre de visites
   derrière), la comparaison avec la semaine d'avant, la piste, et l'agent qui peut la réaliser. Sépare toujours
   mobile / ordinateur.
4. Avant d'écrire, demande à un sous-agent de jouer le Manager : il relit tes constats et rejette ceux qui n'ont pas
   de preuve solide ou qui répètent une piste refusée. Garde seulement ceux qui passent.
5. Écris docs/rapports/analyse/AAAA-MM-JJ.md (date du lundi) : « La semaine en bref » (3 lignes), les constats,
   « Ce que le Manager a écarté et pourquoi », « Questions pour <Prénom> » (oui/non).
6. Enregistre : `git add docs/rapports/analyse && git commit -m "Analyse de la semaine" && git push origin HEAD:main`.
   Si le push est refusé : `git pull --rebase origin main`, puis une seule nouvelle tentative.
7. Ne fais rien d'autre : aucune écriture dans un outil en ligne, aucun autre fichier.
8. Termine par 5 lignes en français : les 3 constats principaux et le nombre de questions pour <Prénom>.
