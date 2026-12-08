# Journal

> États comptables · écran `edition-du-journal` · ancre de l'application : `index.html#etat-journal`

## Objectif

Journal de l'existant (Choisir le journal, Agence, Dates).

## Composition de l'écran



## Paramètres du rapport

- **Journal** (`journal`, select)
- **Agence** (`agence`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Écritures validées uniquement ; totaux débit = crédit par écriture et au total.

## Implémentation

- GET /api/acc/reports/journal/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/etats/etat-journal/` (templates) ou Next.js `app/etats/etat-journal/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Journaux comptables, Opérations
- Mène vers : Opérations
