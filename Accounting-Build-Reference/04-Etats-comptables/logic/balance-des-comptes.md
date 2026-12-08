# Balance

> États comptables · écran `balance-des-comptes` · ancre de l'application : `index.html#etat-balance`

## Objectif

Balance des comptes (Mode d'affichage, Type de compte, Agence, Dates ; Importer / Exporter).

## Composition de l'écran



## Paramètres du rapport

- **Mode d'affichage** (`mode`, select)
- **Type de compte** (`classe`, select)
- **Agence** (`agence`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Soldes d'ouverture = écritures avant la date de début ; mouvements = écritures de la période.
- Total débit = total crédit à chaque niveau ; sous-totaux par classe.

## Implémentation

- GET /api/acc/reports/balance/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/etats/etat-balance/` (templates) ou Next.js `app/etats/etat-balance/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Plan comptable
- Mène vers : Opérations
