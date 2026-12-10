# 3. Brancher tes outils (connecteurs et clés)

## 3.1 Les 5 façons de brancher un outil

| Type | Où ça marche | Comment l'ajouter | Exemples |
|---|---|---|---|
| **Connecteur claude.ai** | partout : app, web, téléphone, **tâches cloud** | claude.ai > **Customize** > **Connectors** > **Browse connectors** | Google Agenda, Gmail, Drive, Sheets, Figma, Miro, Firecrawl, OpenSEO, Adspirer, Shopify, Klaviyo |
| **Extension de bureau** | sessions locales de l'app seulement | Réglages de l'app > **Extensions** | Microsoft Clarity, Control Chrome |
| **Serveur MCP du projet** (`.mcp.json`) | sessions du projet, et tâches cloud à un seul dépôt | `claude mcp add --scope project …`, puis pousser `.mcp.json` sur GitHub | un serveur maison (avancé) |
| **Plugin** (skills + connecteurs en paquet) | là où il est installé ; pour le cloud : `claude.ai/customize/plugins` | `/plugin` dans une session, ou **+** > **Add plugins** | OpenSEO, data, playwright |
| **Script Python + clé API** | partout où le script et la clé sont présents | clé dans `.env` (et dans l'environnement cloud) | Klaviyo, Shopify, Clarity, kie.ai, Trendtrack, OpenAI, Gemini |

À retenir pour le cloud : une tâche cloud voit tes **connecteurs claude.ai** (ceux que tu laisses cochés dans la
tâche), le `.mcp.json` **poussé sur GitHub**, et les **scripts** dont la clé est dans l'environnement cloud.
Elle ne voit **pas** les extensions de bureau ni les serveurs ajoutés en local avec `claude mcp add`.

## 3.2 Ajouter un connecteur claude.ai

1. Sur claude.ai (ou dans l'app) : **Customize** > **Connectors** (ancienne interface : Settings > Connectors) >
   **Browse connectors**. L'annuaire est aussi sur `https://claude.ai/directory`.
2. Cherche l'outil > **Connect** > connecte-toi à l'outil et accepte les autorisations qu'il demande (toi-même :
   ne donne jamais ton mot de passe à Claude).
3. Dans une session de l'app, le bouton **+** à côté de la zone de saisie > **Add connectors** donne accès au même
   annuaire.
4. Outil absent de l'annuaire mais qui a un serveur MCP en ligne : **Add custom connector**, colle l'adresse du
   serveur, puis **Add**.

Ne branche que ce dont tu as besoin : un connecteur donne à Claude le droit de lire **et d'écrire** dans l'outil.

## 3.3 La liste complète du système

| Outil | Type | À quoi il sert | Coût |
|---|---|---|---|
| Google Agenda | connecteur | rappels de vérification, réunions avec les agents | gratuit |
| Gmail | connecteur | lire, résumer, préparer des brouillons (jamais d'envoi sans ton « oui ») | gratuit |
| Google Drive | connecteur | retrouver et ranger fichiers, photos, vidéos | gratuit |
| Google Sheets | connecteur | P&L, tableaux de suivi, compteurs | gratuit |
| Figma | connecteur | lire des maquettes et des références visuelles | compte Figma |
| Miro | connecteur | tableaux blancs, schémas | compte Miro |
| Firecrawl | connecteur | recherche web, lecture de pages (concurrents, documentations) | crédits |
| OpenSEO | connecteur ou plugin | SEO : mots-clés, positions, audits, Search Console, GA4 | crédits |
| Adspirer | connecteur | pubs Meta, Google, TikTok, plus GA4 et Search Console | abonnement |
| Shopify | connecteur officiel **et/ou** scripts | boutique : produits, commandes, remises, thème | — |
| Klaviyo | connecteur officiel **et/ou** scripts | emails : campagnes, flows, segments, statistiques | — |
| Microsoft Clarity | extension de bureau **+** clé API | enregistrements de visites, cartes de chaleur, statistiques | gratuit |
| Control Chrome | extension de bureau | piloter ton Chrome | gratuit |
| Navigateur intégré, Claude in Chrome, contrôle de l'ordinateur | intégrés à l'app | tester ton site comme un client, lire des pages, utiliser une app de ton ordinateur | inclus |
| Docs et pages partagées | intégrés | rapports, pages de relecture « Oui / Non » pour valider des visuels | inclus |
| Tâches programmées | intégré | voir chapitre 6 | inclus (quota) |

**Shopify et Klaviyo : connecteur ou scripts ?** Le kit email et les automatisations cloud ont besoin des
**scripts** (et donc des clés, 3.4 et 3.5). Le connecteur officiel est un plus pour les questions rapides
(« combien de commandes hier ? »). Commence par les clés.

## 3.4 Shopify : créer ton accès API (méthode 2026)

Depuis le 1er janvier 2026, Shopify ne permet plus de créer une « app personnalisée » depuis l'admin de la boutique.
Les anciennes continuent de marcher ; les nouvelles se créent dans le **Dev Dashboard**.
Aide officielle : `https://help.shopify.com/en/manual/apps/install-setup-apps` (rubrique « custom app »).

1. Ouvre `https://dev.shopify.com/dashboard`, connecté avec le compte **propriétaire** de la boutique.
2. Crée une app (**Create app**) : nom « Agents Claude ».
3. Crée une **version** et coche les accès (scopes). Commence en **lecture seule** : `read_products`,
   `read_orders`, `read_customers`, `read_discounts`, `read_themes`, `read_content`. Tu ajouteras l'écriture
   (`write_products`, `write_discounts`, `write_themes`…) dans une nouvelle version, le jour où un agent en a besoin
   et que tu l'as décidé. L'accès aux données clients peut demander une validation de Shopify.
4. **Installe** l'app sur ta boutique.
5. Dans les **Settings** de l'app, copie le **Client ID** et le **Client secret** dans ton `.env` :

```
SHOPIFY_STORE_DOMAIN=ta-boutique.myshopify.com
SHOPIFY_CLIENT_ID=…
SHOPIFY_CLIENT_SECRET=…
```

6. Teste : `python3 kit-email/outils/verifier_cles.py` → tu dois lire `OK    Shopify : boutique « … »`.

Les scripts du kit demandent eux-mêmes un jeton valable 24 h (méthode « client credentials » de Shopify) : rien à
renouveler à la main. Si tu as déjà un ancien jeton (`shpat_…`) d'une app créée avant 2026, mets-le dans
`SHOPIFY_ACCESS_TOKEN` : les scripts l'utilisent en priorité.

| Erreur | Cause | Solution |
|---|---|---|
| `shop_not_permitted` | l'app et la boutique ne sont pas dans la même organisation Shopify | vérifie dans le Dev Dashboard que ta boutique est dans l'organisation de l'app ; sinon recrée l'app depuis le compte propriétaire, en suivant l'aide officielle |
| `app_not_installed` | l'app n'est pas installée sur la boutique | installe-la depuis le Dev Dashboard |
| `application_cannot_be_found` | mauvais Client ID | recopie le Client ID depuis les Settings de l'app |

## 3.5 Klaviyo : la clé privée

1. Klaviyo > ton compte (en bas à gauche) > **Settings** > **API keys** > **Create Private API Key**.
2. Nom : « Agents Claude ». Accès : **Full Access** pour le kit email (il dépose des brouillons ; il n'envoie et ne
   programme rien sans ton « oui »). Pour un agent qui ne fait que lire : **Read-only**.
3. Dans `.env` : `KLAVIYO_PRIVATE_KEY=pk_…`
4. Teste : `python3 kit-email/outils/verifier_cles.py`.

## 3.6 Les autres clés (facultatives)

| Variable (`.env`) | Outil | Où la créer | Pour quoi |
|---|---|---|---|
| `OPENAI_API_KEY` | OpenAI | `https://platform.openai.com/api-keys` | le conseil d'IA (`llm-council`) |
| `GEMINI_API_KEY` | Google Gemini | `https://aistudio.google.com/app/apikey` | le conseil d'IA |
| `CLARITY_API_TOKEN` | Microsoft Clarity | ton projet Clarity > **Settings** > **Data Export** > générer un jeton | la collecte quotidienne (chapitre 6) |
| `KIE_API_KEY` | kie.ai | kie.ai > **API Key** | images et vidéos générées par IA |
| `TRENDTRACK_API_KEY` | Trendtrack | app.trendtrack.io > Workspace settings > API | pubs et emails des concurrents |

Pour les pubs Meta, Google ou TikTok, le connecteur **Adspirer** évite de gérer les clés de chaque régie.

## 3.7 Où vont les clés (et où elles ne vont jamais)

- **Sur ton ordinateur** : dans `.env`. Ouvre-le avec un éditeur de texte (TextEdit en mode « texte brut », ou le
  Bloc-notes) et colle chaque clé après le `=`, sans espace ni guillemets.
- **Dans le cloud** : dans les variables de ton environnement cloud, avec **les mêmes noms** (chapitre 6).
- **Jamais** : dans un message à Claude, dans un fichier envoyé sur GitHub, en clair dans `.mcp.json` (écris
  `${NOM_DE_LA_CLE}` à la place), dans une capture d'écran.
- **Vérifier sans afficher** : `python3 kit-email/outils/verifier_cles.py` sur ton ordinateur ;
  `test -n "$NOM_DE_LA_CLE" && echo présente` dans le cloud.
- **Une clé a fuité ?** Supprime-la dans l'outil et crées-en une nouvelle tout de suite (chapitre 8).
