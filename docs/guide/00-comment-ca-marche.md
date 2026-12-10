# 0. Comment ça marche (5 minutes)

## Le schéma

```
                        TOI  (tu décides, tu valides)
                                  │
                          ┌───────┴───────┐
                          │    MANAGER    │  vérifie, relaie tes décisions,
                          └───────┬───────┘  prépare ton point de la semaine
        ┌───────────┬──────────┬──┴───────┬───────────┬───────────┐
    Boutique     Emails      Créas       SEO       Analyse     Finances
   (Shopify)   (Klaviyo)    (pubs)               (Clarity…)     (P&L)
        └───────────┴────── mêmes règles (CLAUDE.md) ─┴───────────┘
                            même mémoire (tes décisions)
                                  │
                   ton dossier de projet  ⇄  dépôt GitHub privé
                                                  │
                         tâches programmées cloud (ordinateur éteint)
```

## Les 7 idées à retenir

1. **Un seul dossier de projet pour toute ta boutique.** Tous les agents y travaillent : mêmes règles, même mémoire,
   mêmes scripts.
2. **Un agent = une session nommée par métier**, démarrée avec sa fiche de poste. Tu lui parles comme à un salarié
   spécialisé, et tu gardes la même session pendant des semaines.
3. **Les règles communes sont dans `CLAUDE.md`**, les décisions dans la **mémoire**, les erreurs récentes à ne pas
   refaire dans **`docs/coaching/consignes.md`**. Chaque agent lit les trois avant de travailler.
4. **Le Manager ne fait pas le travail des autres.** Il vérifie en lecture seule ce qu'ils annoncent, relaie tes
   décisions, tient le registre et prépare ton point de la semaine.
5. **Brouillon → relecture → programmation.** Rien ne part (email, promo, prix, pub) sans ton « oui » écrit, donné
   dans la conversation de l'agent qui agit.
6. **Tout ce qui est daté est programmé à l'avance dans l'outil lui-même** (remise Shopify avec dates de début et de
   fin, campagne Klaviyo programmée…). Quand l'outil ne sait pas faire, une **tâche cloud** prend le relais. Ton
   agenda ne sert qu'aux **rappels de vérification**. Rien ne doit dépendre de ton ordinateur allumé.
7. **GitHub est le pont avec le cloud.** Une tâche cloud repart d'une copie fraîche de ton dépôt GitHub à chaque
   lancement : ce que tu n'as pas poussé n'existe pas pour elle.

## Où tourne quoi

| | Session (toi + un agent) | Tâche programmée **locale** | Tâche programmée **cloud** |
|---|---|---|---|
| Ordinateur allumé ? | oui | oui, app ouverte et ordi éveillé | **non** |
| Voit tes fichiers | oui | oui | seulement ce qui est sur GitHub |
| Voit ta mémoire | oui | oui | seulement la copie dans `docs/memoire/` |
| Connecteurs claude.ai (Agenda, Drive…) | oui | oui | oui (à cocher dans la tâche) |
| Clés API | fichier `.env` | fichier `.env` | variables de l'environnement cloud |
| Pour quoi faire | le travail avec toi | coach du soir, rapport du vendredi | collectes, analyses, actions datées |

## Une journée type

| Heure | Où | Ce qui se passe |
|---|---|---|
| 7 h | cloud | La collecte du matin récupère les statistiques de la veille et les range sur GitHub. |
| Lundi 8 h | cloud | L'analyse de la semaine écrit son rapport. |
| Journée | sessions | Tu parles à tes agents. Ils préparent des brouillons, tu relis, tu dis « oui », ils programment et vérifient en ligne. |
| 0 h 10 (jour J) | cloud | Une action datée bascule (ex. : flows de Noël), et un 2e passage vérifie 30 minutes après. |
| 9 h (jour J) | ton agenda | Rappel de 1 h : « vérifier la bascule de Noël ». |
| 19 h | local | Le coach relit la journée, écrit les consignes du lendemain et te fait 3 remarques. |
| Vendredi 8 h | local | Le rapport de la semaine pour ton point avec les agents. |

Tu n'es pas obligé de tout monter d'un coup. L'ordre conseillé : le Manager et l'agent Boutique en lecture seule
(semaine 1), puis les emails, puis l'analyse et sa collecte cloud, puis le reste.
