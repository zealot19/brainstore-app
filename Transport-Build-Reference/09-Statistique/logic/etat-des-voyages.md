# Voyages

> Statistique · écran `etat-des-voyages` · ancre de l'application : `index.html#stat-voyages`

## Objectif

Liste des voyages de la période avec remplissage et recettes.

## Composition de l'écran



## Paramètres du rapport

- **Station départ** (`depart`, select)
- **Station arrivée** (`arrivee`, select)
- **Catégorie** (`categorie`, select)
- **Partenaire** (`partenaire`, select)
- **Véhicule** (`vehicule`, select)
- **Date début** (`du`, date)
- **Date fin** (`au`, date)

## Règles de gestion

- Remplissage = billets payés / places en vente.
- Recette brute = billets + bagages + colis du voyage.

## Implémentation

- GET /api/bus/reports/voyages/?… ; export CSV, XLSX, PDF.

### Front-end

- Route Angular `/stat/stat-voyages` (ou Next.js `app/stat/stat-voyages/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : —
