# Trésorerie

> Statistiques · écran `releves-tresorerie` · ancre de l'application : `index.html#stat-tresorerie`

## Objectif

Relevé banque / caisse de l'existant.

## Composition de l'écran



## Paramètres du rapport

- **Banque ou caisse** (`tresor`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Entrées : règlements clients, recettes, transferts reçus ; sorties : règlements fournisseurs, dépenses, transferts émis.

## Implémentation

- GET /api/biz/reports/tresorerie/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-tresorerie/` (templates) ou Next.js `app/stat/stat-tresorerie/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
