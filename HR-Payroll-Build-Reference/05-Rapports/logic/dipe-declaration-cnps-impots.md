# Télé-déclaration

> Rapports · écran `dipe-declaration-cnps-impots` · ancre de l'application : `index.html#rap-tele-declaration`

## Objectif

Génère le fichier DIPE (une ligne par salarié) à téléverser sur le portail de télé-déclaration.

## Composition de l'écran



## Paramètres du rapport

- **Code enregistrement** (`codeEnr`, text)
- **Numéro DIPE** (`numDipe`, text)
- **Clé** (`cle1`, text)
- **Numéro contribuable (NIU)** (`niu`, text)
- **Numéro employeur** (`numEmp`, text)
- **Clé** (`cle2`, text)
- **Régime social** (`regime`, select)
- **Mois** (`mois`, select)
- **Année** (`annee`, select)
- **Nb jours** (`jours`, number)

## Règles de gestion

- Source : bulletins Clôturés (ou Validés) du mois.
- Chaque ligne : n° employeur, clé, n° CNPS salarié, matricule, jours, brut, base cotisable, base imposable, IRPP, CAC, RAV, TDL, CFC.
- Format à largeur fixe ; vérifier la spécification de l'année auprès de la DGI/CNPS avant mise en production.

## Implémentation

- Service `DipeExporter(period).render()` → texte ASCII CRLF ; contrôle de cohérence (Σ lignes = totaux de la paie).

### Front-end

- Route Angular `/rap/rap-tele-declaration` (ou Next.js `app/rap/rap-tele-declaration/page.tsx`).
- Composants : `PageHeader`, `ReportFilters`, `PaperPreview`, export CSV/PDF.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Salaires
- Mène vers : Salaires
