# Kit email Klaviyo pour Claude

Ce dossier remplace une agence email. On l'ouvre dans Claude (onglet Code de l'application, ou Claude Code
dans le terminal) : Claude apprend votre marque, écrit vos flows et vos campagnes à votre charte, les dépose
**en brouillon** dans Klaviyo, et vous relisez avant tout envoi.

## Ce qu'il y a dedans

| Élément | Contenu |
|---|---|
| `CLAUDE.md` | Les règles que Claude suit dans ce projet, lues à chaque session, dont l'onboarding de la marque. |
| `marque/` | Votre marque : `MARQUE.md` (gabarit à remplir avec Claude), `brand.exemple.json` (couleurs, polices, liens), logos provisoires, icônes. |
| `.claude/skills/email-builder/` | Le savoir-faire : process, mise en page, copy, offre irrésistible, plan des flows, délivrabilité, lancement VIP, calendrier de fin d'année, appels Klaviyo, visuels. Et la bibliothèque de blocs. |
| `outils/` | Les petits programmes qui parlent à Klaviyo, Shopify, kie.ai et Trendtrack, le vérificateur de clés, la création des segments d'actifs. |
| `emails/exemple-bienvenue/` | Un email d'exemple avec tous les blocs (photo de démonstration). Ouvrez `E1-visuel.png`. |
| `.env.example` | Le modèle du fichier où vous collez vos clés. |

## Démarrer

1. **Installer** l'application Claude, Python 3 et Google Chrome.
2. **Créer vos clés** : Klaviyo (clé privée, Full Access) et Shopify (app du Dev Dashboard : Client ID et
   Client secret ; ou l'ancien jeton Admin API si vous en avez un d'avant 2026). En option : kie.ai
   (images générées) et Trendtrack (emails des concurrents).
3. **Dézipper** ce dossier, copier `.env.example` en `.env`, y coller vos clés. Ouvrir le dossier dans Claude.
4. Écrire à Claude : **« Installe ce qu'il faut pour le kit, puis vérifie mes clés. »**
5. Puis : **« Lis le kit et commence l'onboarding de ma marque. »** Claude lit votre boutique et votre site,
   vous pose ses questions (cinq au plus à la fois), remplit `marque/MARQUE.md` et crée `marque/brand.json`.
   Vous validez.
6. Puis : **« Construis l'email d'exemple avec ma marque. »** pour voir le rendu.

Le guide pas à pas qui accompagne ce dossier détaille chaque étape, avec les menus exacts.

## L'ordre conseillé

1. **La délivrabilité** : domaine d'envoi dédié et DMARC dans Klaviyo, puis « Crée les segments d'actifs ».
   Les campagnes partent vers les abonnés actifs, jamais vers toute la base (`references/delivrabilite.md`).
2. **Les flows qui rapportent le plus** : bienvenue, commande entamée, panier abandonné, navigation abandonnée.
3. **Les flows suivants** : après achat, cross-sell, winback.
4. **Les campagnes** : 2 par semaine au départ, en alternant un email visuel et un mot du fondateur.
5. **Le Black Friday** avec liste VIP : « On prépare l'offre du Black Friday » (`references/offre-black-friday.md`).

## Trois règles à garder en tête

- **Brouillon d'abord.** Claude n'active, ne programme et n'envoie rien sans votre accord écrit pour cet envoi-là.
- **Un flow en ligne ne se corrige plus par l'API** : on valide tout en brouillon avant d'activer.
- **« C'est fait » veut dire vérifié** : capture relue, liens testés, aperçu Klaviyo regardé avec un vrai
  profil pour les blocs dynamiques.

Le fichier `.env` reste sur votre ordinateur : ne l'envoyez à personne.
