# outils/

Tes scripts maison : les agents y écrivent leurs scripts (collecte du matin, bascules datées, rapports…).
Chaque script lit ses clés dans `.env` ou dans les variables d'environnement, sans jamais les afficher, et a une
option `--essai` s'il écrit en ligne. Les outils Shopify et Klaviyo sont déjà dans `kit-email/outils/`.
