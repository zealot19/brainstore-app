# Bagages

> Statistique · écran `etat-des-bagages` · ancre de l'application : `index.html#stat-bagages`

## Objectif

État des bagages.

## Composition de l'écran



## Paramètres du rapport

- **Station départ** (`depart`, select)
- **Station arrivée** (`arrivee`, select)
- **Caisse** (`caisse`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- —

## Implémentation

- GET /api/bus/reports/bagages/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-bagages` (ou Next.js `app/stat/stat-bagages/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
