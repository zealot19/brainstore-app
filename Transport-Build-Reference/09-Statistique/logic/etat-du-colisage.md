# Colisage

> Statistique · écran `etat-du-colisage` · ancre de l'application : `index.html#stat-colis`

## Objectif

État du colisage.

## Composition de l'écran



## Paramètres du rapport

- **Station départ** (`depart`, select)
- **Station arrivée** (`arrivee`, select)
- **Caisse** (`caisse`, select)
- **Statut** (`statut`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Délai moyen de livraison = livraison − saisie.

## Implémentation

- GET /api/bus/reports/colis/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-colis` (ou Next.js `app/stat/stat-colis/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
