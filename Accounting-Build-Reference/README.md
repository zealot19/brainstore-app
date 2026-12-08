# Brainstore G-Accounting — Build reference

Proposition de refonte du module **G-Accounting V 1.0.6** (comptabilité générale SYSCOHADA révisé), documentée écran par écran.

**Ouvrir `index.html`** : l'application complète, fonctionnelle sans backend (données de démonstration en mémoire : exercice 2026 d'une compagnie de transport, plan comptable SYSCOHADA, 12 journaux, écritures de janvier à novembre), avec visite guidée, recherche ⌘K et bouton **Spec** sur chaque écran.

Spécification backend et base de données : **`ACCOUNTING-BACKEND-DATABASE-SPEC.md`**.

## Structure

```
Accounting-Build-Reference/
├── index.html                ← prototype complet (autonome)
├── assets/                   ← app.css · data.js (spec + données) · engine.js
├── 01-Tableau-de-bord/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 02-Configurations/
│   ├── screens/   9 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     5 documents
├── 03-Saisies-comptables/
│   ├── screens/   4 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     2 documents
├── 04-Etats-comptables/
│   ├── screens/   6 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     6 documents
```

## Menus

### Tableau de bord

La santé financière de l'exercice en un coup d'œil.

- **Tableau de bord** — Chiffre d'affaires, résultat, trésorerie et écritures à traiter.

### Configurations

Paramètres, exercices, plan comptable, modèles de saisie et journaux.

- **Paramétrage** — Exercice courant, numérotation et règles de saisie.
- **Exercices** — Ouvrir, suivre et clôturer les exercices.
- **Plan comptable** — Le plan de comptes SYSCOHADA révisé, ses sous-comptes et leurs soldes.
- **Modèles de saisie** — Des écritures types qui pré-remplissent les lignes et contrôlent les comptes.
- **Journaux comptables** — Les journaux, leur numérotation et les comptes qu'ils mouvementent.

### Saisies comptables

Les écritures, saisies à la main ou importées des autres modules.

- **Opérations** — Saisir, équilibrer, valider et contre-passer les écritures.
- **Transactions** — Les lots d'écritures importés de G-Booking, G-HR & Payroll et G-Business.

### États comptables

Relevé, journal, grand livre, balance, bilan et compte de résultat SYSCOHADA.

- **Relevé de compte** — Les mouvements d'un compte avec le solde progressif.
- **Journal** — Les écritures d'un journal, ligne à ligne, avec leurs totaux.
- **Grand livre** — Tous les mouvements, compte par compte, avec soldes progressifs.
- **Balance** — Balance à six colonnes : ouverture, mouvements, clôture.
- **Bilan** — Actif et passif au format SYSCOHADA révisé.
- **Compte de résultat** — Produits, charges et soldes intermédiaires de gestion.

## Correspondance avec l'existant

| Existant (G-Accounting V 1.0.6) | Proposition |
|---|---|
| Tableau de bord (comptes, opérations, CA, résultat, graphiques par famille de comptes) | Tableau de bord : CA, résultat provisoire, trésorerie, écritures à valider, produits/charges par mois, charges par nature, alertes |
| Exercice courant (Changer l'exercice courant) | Paramétrage › Exercice courant + action « Définir comme exercice courant » dans Exercices |
| Configurations › Paramétrage (format, taille, dernier n° opération et transaction) | Paramétrage (même numérotation + règles de saisie, comptes de clôture, alertes) |
| Configurations › Exercices (Clôturer, Modifier, Annuler, Détail) | Exercices : clôture assistée (résultat, à-nouveaux, exercice suivant), réouverture contrôlée |
| Configurations › Plan comptable (Recherche avancée, Fermer / Ouvrir, création en série) | Plan comptable hiérarchique avec soldes cumulés, filtres par classe, création en série, relevé |
| Configurations › Modèles de saisie (Edition Modèle, Flux Entrée/Sortie, Gestionnaires) | Modèles de saisie + éditeur des lignes (débit, crédit, équilibre, comptes autorisés) |
| Configurations › Journaux comptables (Fermer / Ouvrir, Gestionnaires) | Journaux (même champs + contrôle des comptes de contrepartie) |
| Saisies comptables › Opérations (formulaire Agence, Journal, Modèle, Date, Libellé, Détail + lignes ; Valider / Invalider ; pièces jointes) | Opérations : éditeur d'écriture avec équilibre en direct, raccourcis, visualisation, contre-passation |
| Saisies comptables › Transactions (Importer depuis G-Business, G-Booking, G-HR & Payroll ; Valider / Invalider) | Transactions : assistant d'import avec aperçu et import idempotent |
| États › Relevé de compte, Journal, Bilan, Compte de résultat, Balance, Grand livre | États (mêmes six états, formats SYSCOHADA, export CSV) |
| « Choix R-F-D » (Mode Réel / Fictif / Double) par opération, « Changer le Mode », Mode Expert | **Non repris.** Une seule comptabilité : chaque écriture est réelle et tous les états sont calculés sur les écritures validées. |
