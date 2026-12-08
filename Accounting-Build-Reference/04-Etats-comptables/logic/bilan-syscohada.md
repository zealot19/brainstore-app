# Bilan

> États comptables · écran `bilan-syscohada` · ancre de l'application : `index.html#etat-bilan`

## Objectif

Bilan de l'existant (Agence, Date de référence).

## Composition de l'écran



## Paramètres du rapport

- **Agence** (`agence`, select)
- **Date de référence** (`au`, date)

## Règles de gestion

- Actif : brut, amortissements et dépréciations, net ; passif : capitaux propres (dont résultat), dettes financières, passif circulant, trésorerie passif.
- Les comptes de tiers et de trésorerie sont classés selon le sens de leur solde.
- Contrôle : total actif net = total passif.

## Implémentation

- GET /api/acc/reports/bilan/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/etats/etat-bilan/` (templates) ou Next.js `app/etats/etat-bilan/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Exercices
- Mène vers : Opérations
