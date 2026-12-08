# Paramétrage

> Configurations · écran `parametres-comptables` · ancre de l'application : `index.html#conf-parametrage`

## Objectif

Paramètres de la comptabilité (une ligne par société), dont l'exercice courant.

## Composition de l'écran



## Paramètres

### Exercice courant

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Exercice courant | `exercice` | select | 2026 |
| Devise de tenue | `devise` | text | XAF |

### Numérotation

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Format n° opération | `fmtOpe` | text | %n/%Y |
| Taille n° opération | `tailleOpe` | number | 5 |
| Dernier n° opération | `dernierOpe` | number | 0 |
| Format n° transaction | `fmtTrans` | text | %y%m%d-%H%M%S |
| Taille n° transaction | `tailleTrans` | number | 5 |
| Dernier n° transaction | `dernierTrans` | number | 24 |

### Règles de saisie

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Imputer uniquement des comptes finaux | `saisieFinaux` | toggle | Oui |
| Équilibre débit = crédit obligatoire pour valider | `equilibreObligatoire` | toggle | Oui |
| Autoriser une date hors exercice ouvert | `saisieHorsExercice` | toggle | Non |
| Autoriser la modification d'une écriture validée | `modifierValidee` | toggle | Non |
| Valider automatiquement les écritures importées | `validationImport` | toggle | Non |
| Pièce jointe obligatoire pour valider | `pieceObligatoire` | toggle | Non |

### Clôture

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Résultat : bénéfice | `cptBenefice` | text | 131 |
| Résultat : perte | `cptPerte` | text | 139 |
| Report à nouveau créditeur | `cptRanCrediteur` | text | 121 |
| Report à nouveau débiteur | `cptRanDebiteur` | text | 129 |
| Journal des à-nouveaux | `journalAN` | text | AN |
| Journal de clôture | `journalCloture` | text | CLO |

### Alertes

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Seuil d'alerte de trésorerie (XAF) | `seuilAlerteTresorerie` | number | 10000000 |

## Règles de gestion

- Format : doit contenir %n.
- Dernier n° ≥ plus grand numéro existant de l'exercice.
- L'exercice courant doit être « En cours ».

## Implémentation

- Model `AccountingSettings` 1-1 société, historisé.

### Front-end

- Route Django `/conf/conf-parametrage/` (templates) ou Next.js `app/conf/conf-parametrage/page.tsx`.
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Exercices
- Mène vers : Exercices, Opérations
