---
name: pre-vol
description: Vérifications obligatoires avant de programmer, activer, publier ou envoyer quoi que ce soit (campagne email ou SMS, remise ou code promo, changement daté du site, tâche programmée cloud). À utiliser dès qu'on s'apprête à programmer, activer, publier ou envoyer.
---

# Pré-vol : avant de programmer quoi que ce soit

Tu ne programmes rien tant que chaque point qui s'applique n'est pas coché. Montre la liste remplie à <Prénom> avec
ta demande de « oui ». Ajoute ici chaque nouvelle erreur rencontrée : ce skill grandit avec l'expérience.

## 1. L'accord
- [ ] Le « oui » écrit de <Prénom> pour CETTE action existe dans CETTE conversation (pas relayé, pas d'hier).
- [ ] Rien n'a changé depuis son « oui » ; sinon, redemande.

## 2. Campagne email ou SMS
- [ ] Audience : le segment existe et n'est pas vide (nombre de profils lu à l'instant).
- [ ] Langue : le texte est dans la langue de l'audience ; les liens mènent à la bonne version du site.
- [ ] Exclusions : désinscrits, abonnés inactifs, acheteurs récents si besoin, autres envois du même jour.
- [ ] Date et heure dans le bon fuseau horaire (celui de l'outil et celui des clients).
- [ ] Le code promo cité existe, est actif aux dates d'envoi, avec la bonne valeur.
- [ ] Liens testés un par un ; aperçu regardé avec un vrai profil.
- [ ] Pas de chevauchement avec une campagne programmée par quelqu'un d'autre.

## 3. Remise ou code promo
- [ ] Date de début ET date de fin, dans le fuseau horaire de la boutique.
- [ ] Valeur, minimum d'achat et produits concernés relus.
- [ ] Cumul : un code en pourcentage ne se cumule pas avec un autre code ; réglages de combinaison relus.
- [ ] Testé dans un panier (vide au départ, vidé et code retiré à la fin).
- [ ] Rappel prévu : relire les utilisations 48 h après la création.

## 4. Changement daté du site
- [ ] Dates d'affichage écrites à l'avance dans le thème, dans le fuseau horaire de la boutique.
- [ ] Testé dans un thème en brouillon ; état en ligne relu juste avant d'écrire.
- [ ] Vérifié sur mobile, sur ordinateur, dans chaque langue du site.

## 5. Tâche programmée cloud
- [ ] Script testé sur l'ordinateur, poussé ; `git fetch && git diff --stat origin/main -- <fichiers>` n'affiche rien.
- [ ] Clés présentes dans l'environnement cloud (mêmes noms qu'en local) ; adresses des outils autorisées.
- [ ] Le prompt pousse sur `main`, ne fait rien d'autre, et finit par un compte rendu.
- [ ] Une action datée a son 2e passage de sécurité et une option d'essai ; jamais « Run now » sur la vraie tâche.
- [ ] Seuls les connecteurs utiles sont cochés.

## 6. Après
- [ ] Rappel de vérification dans l'agenda de <Prénom> pour toute bascule datée.
- [ ] Ligne ajoutée au registre (`docs/agents/registre.md`).
- [ ] Vérification en ligne après la programmation ; sinon, dire « programmé, pas encore vérifié ».
