# Fiche des dépenses

> Rapports · écran `etat-des-depenses-salariales` · ancre de l'application : `index.html#rap-fiche-depenses`

## Objectif

Synthèse des décaissements liés au personnel.

## Composition de l'écran



## Paramètres du rapport

- **Type de dépense** (`type`, select)
- **Mode de règlement** (`mode`, select)
- **Banque / caisse** (`tresor`, select)
- **Statut** (`statut`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Source : Paiements (+ missions, formations, allocations payées).

## Implémentation

- GET /api/reports/expenses?from&to&…

### Front-end

- Route Angular `/rap/rap-fiche-depenses` (ou Next.js `app/rap/rap-fiche-depenses/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Types de dépense, Missions, Paiements
- Mène vers : Paiements
