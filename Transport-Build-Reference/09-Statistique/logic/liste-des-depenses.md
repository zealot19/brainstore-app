# Dépenses

> Statistique · écran `liste-des-depenses` · ancre de l'application : `index.html#stat-depenses`

## Objectif

Liste des dépenses validées.

## Composition de l'écran



## Paramètres du rapport

- **Caisse** (`caisse`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- —

## Implémentation

- GET /api/bus/reports/depenses/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-depenses` (ou Next.js `app/stat/stat-depenses/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
