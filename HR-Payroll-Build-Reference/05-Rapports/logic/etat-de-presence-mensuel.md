# Fiche de présence

> Rapports · écran `etat-de-presence-mensuel` · ancre de l'application : `index.html#rap-fiche-presence`

## Objectif

État mensuel de présence imprimable.

## Composition de l'écran



## Paramètres du rapport

- **Type de contrat** (`typeContrat`, select)
- **Agence** (`agence`, select)
- **Poste** (`poste`, select)
- **Service** (`dep`, select)
- **Mode d'affichage** (`affichage`, seg)
- **Mois** (`mois`, select)
- **Année** (`annee`, select)

## Règles de gestion

- Codes : P présent · A absence non justifiée · J absence justifiée · C congé · M mission · F formation · S suspension · • jour non ouvrable / dimanche.
- Les événements reportés dépendent de Paramétrage › Paramètres rapport.

## Implémentation

- GET /api/reports/attendance?… renvoie une matrice personne × jour ; export PDF (WeasyPrint) et Excel (openpyxl).

### Front-end

- Route Angular `/rap/rap-fiche-presence` (ou Next.js `app/rap/rap-fiche-presence/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Emploi du temps, Congés, Absences, Jours non-ouvrables, Formations
- Mène vers : Absences, Congés, Missions, Jours non-ouvrables
