# BrainStore ERP — Guides des tâches / Task guides

**Version 2.0 · 15 décembre / December 2026.** Cette édition remplace les résumés de menus de l'édition 1.1 par des procédures. Commencez par le guide 01, puis ouvrez le guide de votre poste et choisissez votre travail dans le sommaire ou les signets PDF.

**[Six PDF français](Manuels-utilisateur-BrainStore-FR.zip)** · **[Six English PDFs](Manuels-utilisateur-BrainStore-EN.zip)** · **[Sources modifiables / Editable sources](Sources-manuels-BrainStore.zip)**

| Votre travail / Your work | Français | English |
|---|---|---|
| Commencer sa journée, profil, congés, bulletins, messages et calendrier / Start work and use your personal workspace | [01 — Premiers jours](fr/01-prise-en-main.pdf) | [01 — First days](en/01-prise-en-main.pdf) |
| Donner les accès, configurer les documents HTML, copier les variables, imprimer, importer et sauvegarder / Manage access, documents, printing, imports and backups | [02 — Pilotis](fr/02-administration.pdf) | [02 — Pilotis](en/02-administration.pdf) |
| Vendre et réserver, traiter bagages et colis, exploiter les voyages, tenir la caisse / Sell and reserve, handle baggage and parcels, run trips and cash shifts | [03 — Transvia](fr/03-transport.pdf) | [03 — Transvia](en/03-transport.pdf) |
| Acheter, vendre, livrer, compter le stock, régler, rembourser et facturer les abonnements / Buy, sell, deliver, count stock, settle, refund and bill subscriptions | [04 — Mercantis](fr/04-commerce.pdf) | [04 — Mercantis](en/04-commerce.pdf) |
| Ajouter un salarié, gérer son contrat, préparer et payer la paie, traiter les changements / Add employees, manage contracts, prepare/pay payroll and handle changes | [05 — Talencia](fr/05-rh-paie.pdf) | [05 — Talencia](en/05-rh-paie.pdf) |
| Saisir, corriger, importer, contrôler les comptes et clôturer / Enter, correct, import, review accounts and close | [06 — Equilibra](fr/06-comptabilite.pdf) | [06 — Equilibra](en/06-comptabilite.pdf) |

Chaque tâche indique le rôle, l'objectif, les prérequis, les étapes, le résultat et le dépannage. Les travaux quotidiens viennent d'abord, puis les fins de période, les cas occasionnels et la préparation des références. Un travail commence sur une nouvelle page ; les longs tableaux de champs ont une suite identifiée. Les exemples Amour Mezam et XAF sont fictifs et doivent être adaptés à votre période.

Each language has its own six guides. Every task states the role, goal, prerequisites, steps, result and troubleshooting. Daily work comes first, followed by period-end, occasional work and reference setup. Each job starts on a fresh page; long field tables have labelled continuations. Examples use fictional Amour Mezam data and XAF amounts. Button names follow the current interface. Some controls still display French when the app has no English translation; those labels are quoted as displayed. Company record names retain their original names.

## Portée et vérification / Scope and verification

La matrice relie **492 procédures** aux fonctions documentées : **207 procédures rédigées** et **285 fiches de référence composées à partir des formulaires et actions du code**. Ces fiches de référence décrivent chaque champ, ses choix et ses conditions ; elles ne remplacent pas les décisions métier approuvées. Les 409 commandes de création et actions recensées sur les 135 écrans standard ont une correspondance. Ce décompte ne couvre pas automatiquement chaque combinaison de droits, chaque modification de fiche ou chaque écran personnalisé.

Le [compte rendu](VERIFICATION.md), la [matrice](task-coverage.json) et les contrôles [structurels](structure-check.json) / [PDF](pdf-check.json) détaillent les preuves et leurs limites. Les parcours de consultation vérifiés dans le navigateur n'attestent pas l'exécution de toutes les transactions financières. La réception externe d'e-mails/SMS, les imprimantes physiques et la restauration effective ne sont pas certifiées.

**L'essai avec un débutant n'a pas été réalisé.** Le [protocole et la grille vierge](ESSAI-DEBUTANT.md) sont fournis. Cette édition doit encore être éprouvée avec les personnes de chaque poste avant de la déclarer validée par les utilisateurs.

These are end-user and company-manager guides. Platform hosting, institution/package provisioning, module deployment/licensing and replication recovery need a separate operator runbook. Dashboard review, annual transport analysis, SMS-provider setup and the aged balance have their own procedures. Source-action coverage is not a claim that every permission combination or application scenario has been tested.

## Modifier et reconstruire / Edit and rebuild

1. Modifiez les procédures bilingues dans [source/tasks](source/tasks/), et la FAQ/glossaire dans les fichiers `*-fr-help.md` / `*-en-help.md` du même dossier. Chaque fichier JSON est la source canonique ; n'éditez pas seulement le Markdown généré.
2. Si l'interface change, actualisez les inventaires de formulaires et les captures utiles. Ne réutilisez pas une ancienne capture comme preuve du nouveau parcours.
3. Exécutez `compose.py`, puis `validate.py`, dans l'environnement Python Django du projet.
4. Construisez les deux langues avec `build.py fr` et `build.py en` dans un environnement avec Markdown, Node, playwright-core et Chrome. Configurez `NODE_PATH` et `CHROME_PATH` si nécessaire.
5. Exécutez `check_pdfs.py --annotate` avec PyMuPDF pour les signets, continuations et contrôles. Examinez les pages rendues, puis mettez à jour version, date, compte rendu et archives.

Depuis la racine du dépôt, exemple avec les dépendances disponibles dans votre environnement :

```sh
python erp/docs/manuels/source/compose.py
python erp/docs/manuels/source/validate.py
python erp/docs/manuels/source/build.py fr
python erp/docs/manuels/source/build.py en
python erp/docs/manuels/source/check_pdfs.py --annotate
```

Les dépendances de construction ne sont pas nécessaires au serveur ERP. Aucun identifiant ni mot de passe de connexion n'est inclus dans cette livraison. / Build dependencies are separate from the ERP server. This delivery contains no login credentials.

## Procedures added after edition 2.0

The printable guides above predate these controls. Use these current task procedures alongside them until the next PDF edition:

| Task | Français | English |
|---|---|---|
| Contrôler une archive de sortie / Inspect an exit bundle | [Portabilité](../portability-fr.md) | [Portability](../portability.md) |
| Reprendre une vente interrompue / Resume interrupted checkout | [Reprise comptoir](../pos-recovery-fr.md) | [Checkout recovery](../pos-recovery.md) |
| Programmer une règle de paie / Schedule a payroll rule | [Règles futures](../scheduled-payroll-rules-fr.md) | [Future rules](../scheduled-payroll-rules.md) |
| Réconcilier un conflit de stock / Reconcile stock conflict | [Réconciliation](../stock-replication-review-fr.md) | [Reconciliation](../stock-replication-review.md) |
| Corriger une écriture validée / Correct posted accounting | [Procédure actuelle](../accounting-corrections.md) | [Current procedure](../accounting-corrections.md) |

The last linked accounting procedure currently has one source-language edition; the older PDF instructions permitting modification of posted entries are superseded by preservation and linked reversal/replacement.
