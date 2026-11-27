# État récapitulatif

> Statistique · écran `etat-recapitulatif` · ancre de l'application : `index.html#stat-recap`

## Objectif

Récapitulatif de l'activité.

## Composition de l'écran



## Paramètres du rapport

- **Grouper par** (`grouper`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Colonnes : voyages, passagers, recette billets, bagages, colis, frais de route, commission, net.

## Implémentation

- GET /api/bus/reports/recap/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-recap` (ou Next.js `app/stat/stat-recap/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
