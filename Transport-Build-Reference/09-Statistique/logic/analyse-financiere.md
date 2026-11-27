# Analyse financière

> Statistique · écran `analyse-financiere` · ancre de l'application : `index.html#stat-analyse`

## Objectif

Analyse financière par véhicule.

## Composition de l'écran



## Paramètres du rapport

- **Partenaire** (`partenaire`, select)
- **Véhicule** (`vehicule`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Net partenaire = recette brute − commission − frais de route − dépenses tiers.

## Implémentation

- GET /api/bus/reports/analyse/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-analyse` (ou Next.js `app/stat/stat-analyse/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
