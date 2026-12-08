# Partenaires

> Statistiques · écran `releves-partenaires` · ancre de l'application : `index.html#stat-partenaires`

## Objectif

Statistique Partenaires de l'existant (relevé client / fournisseur / détaillé / commercial ; factures réglées / non réglées ; opérations de débit / crédit).

## Composition de l'écran



## Paramètres du rapport

- **État** (`type`, select)
- **Tiers** (`tiers`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Relevé : solde antérieur, factures (débit), avoirs et règlements (crédit), solde progressif.

## Implémentation

- GET /api/biz/reports/partenaires/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/stat/stat-partenaires/` (templates) ou Next.js `app/stat/stat-partenaires/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Clients, Commerciaux
- Mène vers : —
