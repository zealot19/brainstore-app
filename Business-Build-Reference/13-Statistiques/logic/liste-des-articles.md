# Articles

> Statistiques · écran `liste-des-articles` · ancre de l'application : `index.html#stat-articles`

## Objectif

Statistique Article de l'existant.

## Composition de l'écran



## Paramètres du rapport

- **État** (`type`, select)
- **Famille** (`famille`, select)

## Règles de gestion

- Fiche de prix : prix d'achat, de vente, min, max, marge théorique, gammes.

## Implémentation

- GET /api/biz/reports/articles/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-articles/` (templates) ou Next.js `app/stat/stat-articles/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
