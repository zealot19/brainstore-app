# Compte de résultat

> États comptables · écran `compte-de-resultat-syscohada` · ancre de l'application : `index.html#etat-resultat`

## Objectif

Compte de résultat de l'existant (Agence, Date de référence).

## Composition de l'écran



## Paramètres du rapport

- **Agence** (`agence`, select)
- **Date de référence** (`au`, date)

## Règles de gestion

- Du début de l'exercice à la date de référence ; écritures validées hors écriture de clôture.
- Soldes : chiffre d'affaires (XB), valeur ajoutée (XC), excédent brut d'exploitation (XD), résultat d'exploitation (XE), résultat financier (XF), résultat des activités ordinaires (XG), résultat HAO (XH), résultat net (XI).

## Implémentation

- GET /api/acc/reports/resultat/?… ; export PDF, XLSX, CSV.

### Front-end

- Route Django `/etats/etat-resultat/` (templates) ou Next.js `app/etats/etat-resultat/page.tsx`.
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord
- Mène vers : Opérations
