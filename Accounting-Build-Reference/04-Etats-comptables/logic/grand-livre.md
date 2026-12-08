# Grand livre

> États comptables · écran `grand-livre` · ancre de l'application : `index.html#etat-grand-livre`

## Objectif

Grand livre des comptes (Type de compte, Agence, Dates).

## Composition de l'écran



## Paramètres du rapport

- **Type de compte** (`classe`, select)
- **Comptes commençant par** (`prefixe`, text)
- **Agence** (`agence`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Comptes finaux mouvementés uniquement ; solde d'ouverture, mouvements, solde de clôture.

## Implémentation

- GET /api/acc/reports/grandlivre/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/etats/etat-grand-livre/` (templates) ou Next.js `app/etats/etat-grand-livre/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Opérations
- Mène vers : Opérations
