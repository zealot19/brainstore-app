# Stock

> Statistiques · écran `etat-du-stock` · ancre de l'application : `index.html#stat-stock`

## Objectif

Statistique Stock de l'existant (historique / inventaire ; entrées, sorties, mouvements, transformations, vente comptoir, livraison, retour).

## Composition de l'écran



## Paramètres du rapport

- **État** (`type`, select)
- **Magasin** (`magasin`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Valorisation au coût des lots.

## Implémentation

- GET /api/biz/reports/stock/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-stock/` (templates) ou Next.js `app/stat/stat-stock/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Historique
- Mène vers : —
