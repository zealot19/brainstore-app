# État fiscal

> Statistique · écran `etat-fiscal` · ancre de l'application : `index.html#stat-fiscal`

## Objectif

Base de la déclaration fiscale : chiffre d'affaires HT, TVA collectée, par nature de recette.

## Composition de l'écran



## Paramètres du rapport

- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Calculé exclusivement sur les opérations réelles validées ; aucune donnée retraitée.

## Implémentation

- GET /api/bus/reports/fiscal/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-fiscal` (ou Next.js `app/stat/stat-fiscal/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
