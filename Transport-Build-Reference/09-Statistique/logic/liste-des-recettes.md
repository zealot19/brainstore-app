# Recettes

> Statistique · écran `liste-des-recettes` · ancre de l'application : `index.html#stat-recettes`

## Objectif

Liste des recettes par type d'encaissement.

## Composition de l'écran



## Paramètres du rapport

- **Caisse** (`caisse`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Inclut les opérations Recette validées.

## Implémentation

- GET /api/bus/reports/recettes/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-recettes` (ou Next.js `app/stat/stat-recettes/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
