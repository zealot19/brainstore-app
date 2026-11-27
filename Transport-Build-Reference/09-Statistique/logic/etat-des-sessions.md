# Journaux de vente

> Statistique · écran `etat-des-sessions` · ancre de l'application : `index.html#stat-sessions`

## Objectif

Journaux de vente (écart, manquant, excédent, grouper par).

## Composition de l'écran



## Paramètres du rapport

- **Caisse** (`caisse`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- —

## Implémentation

- GET /api/bus/reports/sessions/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-sessions` (ou Next.js `app/stat/stat-sessions/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
