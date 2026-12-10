# ✓ La check-list, de A à Z

Coche au fur et à mesure.

## A. Installer (chapitre 1)
- [ ] Abonnement Claude Pro, Max ou Ultra
- [ ] App de bureau installée, onglet **Code** ouvert
- [ ] Dossier `ma-boutique-agents` créé, avec le contenu de `modeles/projet/` (fichiers cachés compris)
- [ ] `kits/kit-email-klaviyo/` copié dans le dossier sous le nom `kit-email`
- [ ] `.env` créé à partir de `.env.exemple`
- [ ] Python 3, pip et git installés ; `python3 -m pip install -r requirements.txt` lancé
- [ ] Première session : « Lis CLAUDE.md et résume-moi mes règles » fonctionne

## B. GitHub (chapitre 2)
- [ ] Compte GitHub avec double authentification
- [ ] Dépôt **privé** `ma-boutique-agents` créé, vide
- [ ] `gh auth login` fait
- [ ] Premier commit poussé ; `.env` **absent** du dépôt en ligne
- [ ] GitHub relié à Claude sur `claude.ai/code` (accès à ce dépôt seulement)

## C. Connecteurs et clés (chapitre 3)
- [ ] Google Agenda branché
- [ ] Les autres connecteurs utiles branchés (Gmail, Drive, Sheets, Figma, Miro, Firecrawl, OpenSEO, Adspirer…)
- [ ] App Shopify créée dans le Dev Dashboard, en lecture seule, installée ; Client ID et Client secret dans `.env`
- [ ] Clé privée Klaviyo dans `.env`
- [ ] `python3 kit-email/outils/verifier_cles.py` : Shopify et Klaviyo « OK »
- [ ] (Option) clés OpenAI et Gemini pour le conseil d'IA, jeton Clarity, kie.ai, Trendtrack

## D. Skills (chapitre 4)
- [ ] `skills/llm-council/` copié dans `.claude/skills/llm-council/`
- [ ] Skill `pre-vol` relu et adapté
- [ ] (Option) plugins `openseo` et `data` installés

## E. Agents (chapitre 5)
- [ ] `CLAUDE.md` personnalisé (plus aucun `<À REMPLIR>` important)
- [ ] Fiches de poste relues dans `docs/agents/fiches/`
- [ ] Session **Manager** créée et renommée
- [ ] Session **Boutique** créée : état des lieux en lecture seule rendu
- [ ] Session **Emails** créée : onboarding de la marque fait avec le kit email
- [ ] Autres agents selon tes priorités (Créas pubs, SEO, Analyse, Finances)
- [ ] Registre `docs/agents/registre.md` à jour
- [ ] Règle d'agenda donnée au Manager (rappels de vérification)

## F. Ordinateur éteint (chapitre 6)
- [ ] Environnement cloud `boutique` créé : domaines autorisés, variables, script d'installation
- [ ] Première tâche cloud créée (ex. collecte du matin), testée avec **Run now**, compte rendu lu
- [ ] Tâche locale **Coach du soir** (chaque jour 19 h)
- [ ] Tâche locale **Rapport du vendredi** (vendredi 8 h)
- [ ] **Keep computer awake** activé
- [ ] Chaque tâche notée dans le registre

## G. Routine
- [ ] Chaque matin : « git pull » (récupérer le travail de la nuit)
- [ ] Chaque soir : « pousse sur GitHub »
- [ ] Chaque vendredi : rapport lu, point avec le Manager, décisions notées en mémoire
- [ ] Chaque mois : ménage de la mémoire et des consignes, revue des clés et des connecteurs inutiles
