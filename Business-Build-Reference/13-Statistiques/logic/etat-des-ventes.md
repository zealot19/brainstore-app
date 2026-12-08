# Ventes

> Statistiques · écran `etat-des-ventes` · ancre de l'application : `index.html#stat-ventes`

## Objectif

Statistique Vente de l'existant.

## Composition de l'écran



## Paramètres du rapport

- **État** (`type`, select)
- **Factures** (`statut`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Marge = net HT − coût des articles vendus.

## Implémentation

- GET /api/biz/reports/ventes/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-ventes/` (templates) ou Next.js `app/stat/stat-ventes/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
