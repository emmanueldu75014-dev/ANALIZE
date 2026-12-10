# Tâche cloud datée (une seule fois) + 2e passage de sécurité

**À utiliser seulement quand l'outil ne sait pas programmer l'action lui-même.** Une remise Shopify a ses propres
dates de début et de fin, une campagne Klaviyo se programme : pas besoin de tâche cloud pour ça.
Exemples où il en faut une : passer des flows Klaviyo en version « Noël » à minuit puis revenir le 26, retirer un
produit cadeau d'une collection le 1er janvier, mettre à jour une liste juste avant un envoi.

## Avant (dans la conversation de l'agent qui prépare la bascule)
1. **Ton « oui » écrit** pour cette action précise. Pendant la tâche, personne ne peut valider : elle fait exactement
   ce que tu as validé, rien de plus.
2. **Un script testé** (ex. `outils/bascule_flows.py`) qui :
   - relit l'état en ligne ;
   - ne fait l'action **que si elle n'est pas déjà faite** (on peut le lancer deux fois sans risque) ;
   - relit après l'écriture et affiche « OK » ou « ÉCHEC » avec le détail ;
   - a une option `--essai` qui montre ce qu'il ferait, sans rien changer.
3. **Poussé** sur GitHub, vérifié avec `git fetch && git diff --stat origin/main -- outils/`.
4. **Testé** : sur ton ordinateur avec `--essai`. Jamais « Run now » sur la vraie tâche : elle ferait l'action tout
   de suite. (Pour tester dans le cloud : une copie de la tâche, dont le prompt lance le script avec `--essai`.)

## Les deux tâches et le rappel

| Tâche | Trigger | Rôle |
|---|---|---|
| « Bascule Noël — action » | **Once**, le JJ/MM à **0 h 10** | fait l'action, relit le résultat |
| « Bascule Noël — 2e passage » | **Once**, le JJ/MM à **0 h 40** | relit ; refait l'action seulement si elle n'est pas faite |
| Rappel dans ton agenda | le JJ/MM à 9 h, durée 1 h | « Vérifier la bascule de Noël » |

Réglages communs : **Cloud** ; ton dépôt ; environnement `boutique` ; modèle rapide (Sonnet) ; **Connectors** :
aucun. Note les deux tâches dans `docs/agents/registre.md`. Après leur lancement, elles se désactivent seules.

## Prompt de l'action

---

Tu es la bascule « <nom de la bascule> » de <Ma Boutique>. Tâche automatique, lancée une seule fois : personne ne
peut te répondre pendant la tâche.
Ce que <Prénom> a validé le JJ/MM : <décrire l'action exacte, ex. « remplacer les 4 flows normaux par les 4 flows de
Noël, et rien d'autre »>.
1. Lis CLAUDE.md.
2. Lance : `python3 -m pip install -q -r requirements.txt`
3. Vérifie la clé SANS l'afficher : `test -n "$KLAVIYO_PRIVATE_KEY" && echo "clé présente" || echo "CLÉ ABSENTE"`.
   Si elle est absente : arrête-toi et termine par « ÉCHEC : clé absente ».
4. Lance une seule fois : `python3 outils/bascule_flows.py --vers noel`
5. Ne fais rien d'autre : pas de nouvelle tentative, pas d'autre script, aucune autre écriture en ligne, pas de commit.
6. Termine par un compte rendu en français : la sortie du script (OK ou ÉCHEC), ce qui a changé, tout problème.

## Prompt du 2e passage

---

Tu es le 2e passage de sécurité de la bascule « <nom de la bascule> » de <Ma Boutique>. Tâche automatique : personne
ne peut te répondre pendant la tâche.
Ce que <Prénom> a validé le JJ/MM : <la même description que l'action>.
1. Lis CLAUDE.md, puis lance `python3 -m pip install -q -r requirements.txt`.
2. Vérifie la clé SANS l'afficher (comme l'action).
3. Lance `python3 outils/bascule_flows.py --vers noel --essai` : il dit si la bascule est déjà faite.
4. Si elle est faite : ne change rien. Si elle n'est pas faite : lance une seule fois
   `python3 outils/bascule_flows.py --vers noel`.
5. Ne fais rien d'autre.
6. Termine par un compte rendu en français : « déjà fait » ou « refait », la sortie du script, tout problème.
