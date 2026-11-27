# Liste du personnel

> Rapports · écran `registre-du-personnel` · ancre de l'application : `index.html#rap-liste-personnel`

## Objectif

Registre du personnel (obligation légale) et listes de contrôle.

## Composition de l'écran



## Paramètres du rapport

- **Type de liste** (`liste`, select)
- **Pays de naissance** (`pays`, select)
- **Civilité** (`sexe`, select)
- **Statut civil** (`civil`, select)

## Règles de gestion

- Personnel employé : uniquement les contrats En cours ou Suspendus.

## Implémentation

- GET /api/reports/staff?type&…

### Front-end

- Route Angular `/rap/rap-liste-personnel` (ou Next.js `app/rap/rap-liste-personnel/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Personnel, Personnel employé
