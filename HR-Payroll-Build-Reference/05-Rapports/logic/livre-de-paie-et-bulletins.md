# Fiche de paie

> Rapports · écran `livre-de-paie-et-bulletins` · ancre de l'application : `index.html#rap-fiche-paie`

## Objectif

Livre de paie et impression des bulletins en masse.

## Composition de l'écran



## Paramètres du rapport

- **Agence** (`agence`, select)
- **Poste** (`poste`, select)
- **Grade** (`grade`, select)
- **Mode de règlement** (`mode`, select)
- **Grouper par** (`grouper`, select)
- **Statut** (`statut`, select)
- **Mois** (`mois`, select)
- **Année** (`annee`, select)

## Règles de gestion

- Source : bulletins de la période (générer la paie avant).
- Totaux par groupe et total général : Brut, CNPS, IRPP+CAC, autres retenues, Net, charges patronales.

## Implémentation

- GET /api/reports/payroll-book?…; export PDF des bulletins (un par page) et Excel du livre.

### Front-end

- Route Angular `/rap/rap-fiche-paie` (ou Next.js `app/rap/rap-fiche-paie/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Salaires
- Mène vers : Salaires
