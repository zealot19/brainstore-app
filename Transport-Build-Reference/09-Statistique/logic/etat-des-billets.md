# Billets

> Statistique · écran `etat-des-billets` · ancre de l'application : `index.html#stat-reservations`

## Objectif

État des réservations (filtres de l'existant : client, type, sens, mode, caisse, banque, retardataire, transit, avance, bagage).

## Composition de l'écran



## Paramètres du rapport

- **Station départ** (`depart`, select)
- **Station arrivée** (`arrivee`, select)
- **Catégorie** (`categorie`, select)
- **Caisse** (`caisse`, select)
- **Mode de paiement** (`mode`, select)
- **Statut** (`statut`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Montant = montant perçu net des remboursements.

## Implémentation

- GET /api/bus/reports/reservations/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-reservations` (ou Next.js `app/stat/stat-reservations/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
