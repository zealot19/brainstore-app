# Règlements

> Statistiques · écran `etat-des-reglements` · ancre de l'application : `index.html#stat-reglements`

## Objectif

Statistique Règlement de l'existant (mode, encaissés / non encaissés, avec / sans retenue).

## Composition de l'écran



## Paramètres du rapport

- **État** (`sens`, select)
- **Mode** (`mode`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Totaux par mode et par statut.

## Implémentation

- GET /api/biz/reports/reglements/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-reglements/` (templates) ou Next.js `app/stat/stat-reglements/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
