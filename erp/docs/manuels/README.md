# Manuels utilisateur — BrainStore ERP

**Révision en cours :** l'édition PDF 1.1 ci-dessous ne constitue pas une documentation complète des tâches. La [révision métier 2.0](REWRITE-2026-12-15.md) remplace les résumés par des procédures détaillées en français et en anglais. Les sources de travail ne sont pas encore une édition PDF validée.

Série française continuée le 14 décembre 2026. Les six guides sont organisés par rôle et par tâche : objectif, prérequis, étapes, résultat et traitement des erreurs. Les exemples utilisent la société de démonstration Amour Mezam ; ils ne remplacent pas les règles métier validées par votre entreprise.

**[Télécharger les six PDF ensemble](Manuels-utilisateur-BrainStore-FR.zip)** — 101 pages, 120 tâches. Le [compte rendu de vérification](VERIFICATION.md) précise les contrôles effectués et leur portée.

| Manuel PDF | Destinataires principaux | Contenu |
|---|---|---|
| [01 — Prise en main et Espace personnel](fr/01-prise-en-main.pdf) | Tous les utilisateurs | Connexion, navigation, profil, congés, bulletins, tâches et messages. |
| [02 — Pilotis · Administration](fr/02-administration.pdf) | Administrateur informatique | Société, agences, rôles, utilisateurs, documents HTML, copie des variables, imprimantes et sauvegardes. |
| [03 — Transvia · Transport](fr/03-transport.pdf) | Exploitation, guichetiers, agents colis et caissiers | Planification, billets, bagages, colis, départs/arrivées et clôture des caisses. |
| [04 — Mercantis · Commerce & Stock](fr/04-commerce.pdf) | Acheteur, commercial, magasinier et finance | Documents liés, POS, stock, règlements, transferts et suivi commercial. |
| [05 — Talencia · RH & Paie](fr/05-rh-paie.pdf) | RH, direction, comptable et finance | Dossiers et contrats, événements, calcul, validation, paiement et clôture de la paie. |
| [06 — Equilibra · Comptabilité](fr/06-comptabilite.pdf) | Comptable et direction | Configuration, saisie, imports, lots partiels, états, exports et clôture. |

Lisez le manuel 01, puis celui de votre poste. Les accès restent limités par votre profil, vos agences et vos ressources attribuées. Une action absente n'est pas une raison pour utiliser le compte d'un collègue.

## Noms des modules

Les noms affichés sont désormais **Pilotis** (Administration), **Transvia** (Transport), **Mercantis** (Commerce et stock), **Talencia** (RH et paie) et **Equilibra** (Comptabilité). Les codes techniques et les noms de fichiers restent stables. Cette édition 1.1 actualise les textes ; certaines captures de l’édition initiale montrent encore les anciens noms avec « G- » et la présentation avant compactage. Les commandes décrites restent les mêmes.

## Sources et limites

Les [sources Markdown](source/fr/) et les scripts de construction sont conservés avec les captures. Les libellés et procédures ont été contrôlés dans les vues, formulaires et services actuels ; les captures sont issues de la démonstration locale. Ce sont des guides d'utilisation, pas la certification de chaque scénario ou des obligations légales d'une entreprise.

Les limites connues qui changent la marche à suivre sont signalées dans les guides concernés : retrait des bagages à destination, erreurs possibles d'écritures simultanées sur SQLite, lots comptables partiellement validés. Les exemples ne prouvent pas l'envoi d'e-mails/SMS externes, la sortie d'une imprimante physique ou une restauration de sauvegarde. Les données, dates et profils des captures sont illustratifs.

Le premier manuel existant a été conservé et précisé : le samedi compte dans le calcul actuel des congés ; les bulletins se lancent avec leur bouton d'impression ; les messages internes et leurs pièces jointes ne doivent pas être confondus avec les e-mails externes.

## Construire les PDF

Depuis `erp/`, utilisez un environnement Python contenant `Markdown`, Node avec `playwright-core` et Google Chrome. Définissez `CHROME_PATH` si Chrome est installé ailleurs. Les dépendances de construction ne font pas partie du serveur ERP.

```sh
python docs/manuels/source/build.py fr
```

Pour un seul guide :

```sh
python docs/manuels/source/build.py fr 04-commerce
```

Si `playwright-core` est installé à part, renseignez `NODE_PATH` vers son répertoire `node_modules`. `KEEP_HTML=1` conserve les HTML intermédiaires. Le builder génère les PDF dans `fr/` ; le contrôle visuel des pages reste nécessaire après toute modification de contenu ou de style.

Aucun compte de test ni mot de passe n'est inclus dans les manuels. Le fichier de connexion Amour Mezam est livré séparément dans les documents de simulation.
