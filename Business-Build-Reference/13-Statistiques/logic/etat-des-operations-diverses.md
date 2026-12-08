# Opérations diverses

> Statistiques · écran `etat-des-operations-diverses` · ancre de l'application : `index.html#stat-od`

## Objectif

Statistique Opérations diverses de l'existant (par contrepartie).

## Composition de l'écran



## Paramètres du rapport

- **Type** (`type`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Opérations validées uniquement.

## Implémentation

- GET /api/biz/reports/od/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-od/` (templates) ou Next.js `app/stat/stat-od/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Dépenses, Recettes, Opérations clients, Opérations fournisseurs
- Mène vers : —
