# Tableau de bord

> Tableau de bord · écran `sante-financiere` · ancre de l'application : `index.html#tableau-de-bord`

## Objectif

Accueil du comptable : les indicateurs de l'exercice courant et ce qui reste à faire.

## Composition de l'écran

- Tuiles : Chiffre d'affaires de l'exercice, Résultat provisoire, Trésorerie disponible, Écritures validées, Écritures à valider, Comptes utilisables.
- Graphique : produits et charges par mois.
- Trésorerie par compte (banques, Mobile Money, caisses).
- Charges par nature (classes 60 à 68).
- À traiter : écritures en brouillon, écritures déséquilibrées, transactions importées non validées, comptes de tiers à solde anormal, trésorerie sous le seuil d'alerte.

## Règles de gestion

- Toutes les valeurs portent sur l'exercice courant et les écritures validées (sauf « à valider »).
- CA = soldes créditeurs des comptes 70 ; résultat = produits (7, 82) − charges (6, 81, 89).

## Implémentation

- GET /api/acc/dashboard/?exercice= ; cache 60 s ; invalidé à chaque validation d'écriture.

### Front-end

- Route Django `/dash/tableau-de-bord/` (templates) ou Next.js `app/dash/tableau-de-bord/page.tsx`.
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Opérations, Transactions, Bilan, Compte de résultat
