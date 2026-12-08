# Achats

> Statistiques · écran `etat-des-achats` · ancre de l'application : `index.html#stat-achats`

## Objectif

Statistique Achat de l'existant (état, liste, analyse ; factures réglées / non réglées ; DOIT / AVOIR).

## Composition de l'écran



## Paramètres du rapport

- **État** (`type`, select)
- **Factures** (`statut`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Montants HT, taxes et TTC ; avoirs déduits.

## Implémentation

- GET /api/biz/reports/achats/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-achats/` (templates) ou Next.js `app/stat/stat-achats/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
