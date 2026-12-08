# Relevé de compte

> États comptables · écran `releve-de-compte` · ancre de l'application : `index.html#etat-releve`

## Objectif

Relevé de compte de l'existant (Compte, Agence, Dates).

## Composition de l'écran



## Paramètres du rapport

- **Compte** (`compte`, select)
- **Agence** (`agence`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Solde antérieur = soldes des écritures validées avant la date de début (à-nouveaux inclus).
- Solde progressif après chaque ligne.

## Implémentation

- GET /api/acc/reports/releve/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/etats/etat-releve/` (templates) ou Next.js `app/etats/etat-releve/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Plan comptable
- Mène vers : Opérations
