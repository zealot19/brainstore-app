# Flux de trésorerie

> Statistique · écran `flux-de-tresorerie` · ancre de l'application : `index.html#stat-flux`

## Objectif

Flux de trésorerie.

## Composition de l'écran



## Paramètres du rapport

- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Solde fin = solde début + entrées − sorties.

## Implémentation

- GET /api/bus/reports/flux/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-flux` (ou Next.js `app/stat/stat-flux/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
