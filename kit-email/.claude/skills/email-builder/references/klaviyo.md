# Klaviyo — ce qui marche, ce qui piège

Clé : `KLAVIYO_PRIVATE_KEY` dans `.env`. En-têtes : `Authorization: Klaviyo-API-Key <clé>`,
`revision: 2026-07-15`, `accept: application/vnd.api+json`. En cas de 429 : attendre et réessayer.

## Lire (libre)
- Les flows et leur définition : `GET flows/{id}/?additional-fields[flow]=definition`. Le meilleur modèle
  pour la syntaxe d'un déclencheur, d'un filtre, d'un délai, et pour l'expéditeur (`from_email`,
  `from_label`).
- Les métriques : `GET metrics/` (repérer « Placed Order », « Started Checkout », « Added to Cart »,
  « Viewed Product », « Ordered Product », « Bounced Email » ; s'il y en a deux du même nom, prendre
  celle de Shopify).
- Les chiffres : `POST flow-values-reports/` et `POST campaign-values-reports/` (ce sont des lectures)
  avec `statistics` [recipients, opens_unique, clicks_unique, conversions, conversion_value,
  spam_complaints, unsubscribes, bounced], `timeframe`, `conversion_metric_id` = Placed Order.
- Les segments : `GET segments/{id}/?additional-fields[segment]=profile_count`.

## Écrire en brouillon (après accord)
- Image : `POST image-upload/` en multipart (`file`, `name`) → `data.attributes.image_url`.
- Template : `POST templates/` `{type: template, attributes: {name, editor_type: "CODE", html}}`.
  Désinscription : `{% unsubscribe %}`. → `scripts/push_klaviyo.py` fait ces deux étapes.
- Segment : `POST segments/` avec `definition.condition_groups` (les groupes sont liés par ET, les
  conditions d'un groupe par OU). Le compte arrive en 1 à 3 minutes. Les segments d'actifs :
  `outils/segments.py` (voir `delivrabilite.md`).
- Campagne en brouillon : `POST campaigns/` avec son `campaign-messages` en ligne, puis
  `POST campaign-message-assign-template/` (Klaviyo copie le template). Elle reste en brouillon tant
  qu'on n'appelle pas `campaign-send-jobs/`.
- Flow en brouillon : `POST flows/` avec `definition` (`triggers`, `profile_filter`, `actions` avec
  `temporary_id`, `type` time-delay / send-email, `links.next`, et `entry_action_id`). Copier la forme
  exacte depuis la définition d'un flow existant du compte.

## Envoyer (second accord, à chaque fois)
- Activer un flow : `PATCH flows/{id}` `{attributes: {status: "live"}}`.
- Programmer une campagne : `POST campaign-send-jobs/`. Réglage habituel : `send_strategy` `static`,
  `is_local: true` (9 h à l'heure de chaque destinataire), Smart Sending actif hors lancement.
  Audience : un segment d'actifs, avec les exclusions de `delivrabilite.md`. Jamais toute la liste.

## Les pièges
1. **Un flow ne se modifie pas par l'API** : ni les délais, ni le nom, ni le déclencheur. Seul le statut
   change. Tout figer avant de créer, et bien nommer dès la création.
2. **Une fois en ligne, les emails d'un flow sont verrouillés.** Corriger = créer un nouveau flow en
   brouillon, compter les profils en cours dans l'ancien, basculer sur accord.
3. **Les templates d'un flow ou d'une campagne sont des copies** : modifier le template de base ne
   change pas l'email déjà rattaché.
4. **Filtre trop large** : « contient [mot du produit] » attrape aussi les accessoires qui portent le même
   mot. Tester le filtre d'un déclencheur sur les 200 dernières commandes et lister ce qu'il prend et ce
   qu'il rate.
5. **Segment sur les articles d'une commande** : filtrer « Items contient … » sur Placed Order ne trouve
   rien (c'est une liste). Utiliser la métrique **Ordered Product** et sa propriété **Name**. Un segment
   à 0 profil est un filtre faux, pas un segment « en cours ».
6. **Engagement d'un flow** : « a ouvert ou cliqué dans les 60 jours ». Pour les segments d'actifs des
   campagnes, la définition complète (abonné ET ouvert, cliqué, commandé ou inscrit) est dans
   `delivrabilite.md` : la condition « abonné » empêche d'écrire à quelqu'un qui a commandé sans
   jamais s'inscrire.
7. **Smart Sending** (16 h par défaut) : deux flows sur le même déclencheur, ou trois envois le même
   jour, et l'un saute sans prévenir.
8. **Blocs dynamiques** : les balises `event.…` ne se remplissent que dans un flow déclenché par cet
   événement. Toujours regarder l'aperçu Klaviyo avec un profil qui l'a déclenché.
9. **Pas d'envoi test par l'API** : il se fait dans l'interface (Aperçu → Envoyer un test).
10. **Les liens** : version française du site, jamais une autre langue. Lien avec code appliqué :
    `/discount/CODE?redirect=/collections/…` ; les paramètres de suivi de Klaviyo traversent la
    redirection.
11. **« Bounced Email » n'existe qu'après le premier envoi** : sur un compte neuf, la métrique est
    absente et l'exclusion des rebonds ne peut pas encore être posée. La rajouter dès qu'elle apparaît.

## Balises utiles
- Prénom : `Bonjour{% if first_name %} {{ first_name|title }}{% endif %},`
- Commande entamée (Started Checkout) : voir `K.cart()` dans `scripts/blocks.py`.
- Produit vu (Viewed Product) : `{{ event.ImageURL }}`, `{{ event.Name }}`, `{{ event.Price }}`,
  `{{ event.URL }}`.
