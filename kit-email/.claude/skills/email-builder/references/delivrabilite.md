# La délivrabilité — écrire aux bonnes personnes, rester en boîte de réception

Un email qui arrive en spam ne vend rien, et une boîte qui se fait classer en spam par Gmail le reste
longtemps. Les règles ci-dessous passent avant le calendrier : une campagne qui ne les respecte pas ne
part pas.

## 1. Jamais toute la base

On n'envoie **jamais** une campagne à la liste entière. Les inactifs n'ouvrent pas, Gmail et Outlook le
voient, et la marque glisse en spam pour tout le monde, actifs compris. Chaque campagne part vers un
segment d'actifs, avec ses exclusions.

## 2. Les trois segments d'actifs

Un actif = **abonné à l'email** (consentement marketing) **ET**, dans la période, a **ouvert**, **cliqué**,
**commandé** ou **s'est inscrit**. Les deux conditions ensemble : la première évite d'écrire à quelqu'un
qui a commandé sans jamais accepter les emails ; la seconde écarte ceux qui ne lisent plus.

| Segment | Période | Usage |
|---|---|---|
| Actifs 30 jours | 30 derniers jours | **par défaut**, pour toute campagne |
| Actifs 60 jours | 60 derniers jours | quand les chiffres des envois aux 30 jours sont bons (§ 5) |
| Actifs 90 jours | 90 derniers jours | **réservé aux gros lancements** (Black Friday, Nouvel An, soldes), et seulement si les 60 jours sont sains |

Dans Klaviyo : un groupe « peut recevoir des emails marketing » ET un groupe en OU (« Opened Email »
au moins une fois dans les N derniers jours · « Clicked Email » · « Placed Order » · « ajouté à la liste »
dans les N derniers jours). Les groupes sont liés par ET, les conditions d'un groupe par OU.

**`outils/segments.py` crée ces trois segments** (après un « oui », comme tout ce qui
s'écrit dans Klaviyo). Relire ensuite la taille de chacun : un segment à 0 est
un filtre faux.

## 3. Les exclusions de chaque campagne

Toujours exclues, en plus du segment choisi :
- **3 emails reçus en 30 jours sans une seule ouverture** (« Received Email » au moins 3 fois ET
  « Opened Email » 0 fois dans les 30 derniers jours) ;
- **les rebonds** (« Bounced Email » au moins une fois). Attention : la métrique « Bounced Email »
  n'existe dans Klaviyo **qu'après le premier envoi**. Sur un compte neuf, on ne peut pas encore poser
  cette exclusion : l'ajouter dès qu'elle apparaît, puis la remettre sur chaque campagne.

Pendant un lancement, on ajoute : les personnes qui ont déjà commandé depuis l'ouverture
(`lancement-vip.md`).

## 4. Le domaine d'envoi, avant la première campagne

- **Un domaine d'envoi dédié** dans Klaviyo (Settings → Domains), par exemple `mail.<domaine>` ou
  `news.<domaine>` : les enregistrements DNS que Klaviyo donne sont ajoutés chez l'hébergeur du domaine,
  puis vérifiés dans Klaviyo.
- **DMARC** publié sur le domaine principal (au minimum `v=DMARC1; p=none;` avec une adresse de rapport),
  avec SPF et DKIM alignés. Sans lui, Gmail et Yahoo refusent ou classent en spam les envois en nombre.
- Ces deux points se vérifient **avant la première campagne**. Ce sont des réglages du compte et du DNS :
  Claude explique et vérifie, le propriétaire les fait (ou donne un accord explicite pour chaque étape).

## 5. Un domaine neuf se chauffe

Un domaine qui n'a jamais envoyé, ou un nouveau domaine d'envoi, n'a pas de réputation. On commence
petit et on monte :
- les premières semaines : les actifs 30 jours seulement, en commençant par les plus engagés (ouvert ou
  cliqué récemment) ;
- on élargit (60 jours) quand les seuils du § 6 sont tenus sur plusieurs envois d'affilée ;
- **2 campagnes par semaine au départ**, pas plus. On augmente la cadence quand les chiffres tiennent.

## 6. Les seuils, après chaque envoi

| Mesure | Seuil | Si dépassé |
|---|---|---|
| Plaintes pour spam | **< 0,1 %** (à **0,3 %**, Gmail bloque) | revenir aux actifs 30 jours, revoir la fréquence et le contenu |
| Désinscriptions | **< 0,5 %** | le message ou la cadence ne correspond pas : alléger, cibler |
| Rebonds | **< 1 %** | nettoyer la liste, vérifier la source des inscriptions |

Juger une campagne au **taux de clic** et au **chiffre d'affaires par destinataire**, pas au taux
d'ouverture : la protection de la vie privée d'Apple Mail ouvre les emails automatiquement et gonfle ce
chiffre. Une ouverture n'est pas une lecture.

Les chiffres se lisent avec `POST campaign-values-reports/` (`klaviyo.md`), à J+2 puis à J+7.

## 7. Avant chaque campagne, cocher

- segment choisi (30 j par défaut) et sa taille relue ;
- exclusions posées (non-ouvreurs, rebonds s'ils existent, acheteurs pendant un lancement) ;
- domaine d'envoi dédié et DMARC en place ;
- pas plus de 2 campagnes cette semaine (hors lancement) ;
- Smart Sending actif (hors jour J d'un lancement).
