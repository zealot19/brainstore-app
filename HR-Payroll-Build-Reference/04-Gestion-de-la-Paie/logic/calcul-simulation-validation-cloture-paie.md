# Salaires

> Gestion de la Paie · écran `calcul-simulation-validation-cloture-paie` · ancre de l'application : `index.html#paie-salaires`

## Objectif

Cœur du module : le moteur de paie produit un bulletin par contrat actif pour la période.

## Composition de l'écran

- Filtres : Type de paie (Globale / Définitive / Simulée), Mois, Année, Recherche avancée (Type contrat, Poste, Agence, Clôturé, Réglé).
- Barre d'actions : Lancer la simulation · Valider · Invalider · Clôturer · Annuler la clôture · Supprimer · Bulletin de paie · Recharger.
- Colonnes : Matricule, Nom, Poste, Agence, Base, Avantages, Brut, Retenues, Charges, Net, Statut.
- Pied de tableau : totaux de la sélection filtrée.
- Clic sur une ligne : bulletin de paie détaillé (gains, retenues salariales, charges patronales, net à payer, cumuls).

## Règles de gestion

- Statuts du bulletin : Simulé → Validé → Clôturé. Invalider : Validé → Simulé. Annuler la clôture : Clôturé → Validé (droit administrateur).
- Relancer la simulation recalcule uniquement les bulletins Simulés ; les Validés sont conservés.
- Clôturer exige que 100 % des bulletins de la période soient Validés ; la période devient non modifiable (congés, absences, éléments, prêts de ce mois en lecture seule).
- Supprimer : uniquement des bulletins Simulés.
- Contrat Suspendu ou Arrêté avant la période ⇒ exclu.
- Calcul (Cameroun, paramétrable) : Brut = Base (prorata jours) + Σ avantages ; CNPS sal. = 4,2 % × min(SALCNPS, 750 000) ; IRPP = barème annuel sur (SALIMP×12×0,70 − CNPS×12 − 500 000)/12 si brut ≥ 62 000 ; CAC = 10 % IRPP ; CFC = 1 % brut ; RAV et TDL par barème ; Net = Brut − retenues salariales − prêts − absences non payées.
- Charges patronales : CNPS PVID 4,2 % + PF 7 % + AT 1,75 % (plafonnés), CFC 1,5 %, FNE 1 %.

## Implémentation

- Models `PayRun(period, kind, status, params_snapshot)`, `Payslip(run, contract, base, gross, deductions, employer_charges, net, status)`, `PayslipLine(payslip, code, label, base, rate, employee_amount, employer_amount, kind gain|deduction|charge)`.
- Service `PayrollEngine.simulate(period, filters)` exécuté en tâche asynchrone (Celery) avec barre de progression via WebSocket/polling.
- Calcul en `Decimal`, arrondi au franc (XAF sans décimales).
- Clôture : écriture comptable OD de salaires vers G-Accounting (661/664/42/43).

### Front-end

- Route Angular `/paie/paie-salaires` (ou Next.js `app/paie/paie-salaires/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Paramétrage, Retenues sur salaire, Dossier salarié, Personnel employé, Congés, Absences, Suspensions, Éléments de paie, Prêts / Avances, Paiements, Fiche de paie, Télé-déclaration
- Mène vers : Éléments de paie, Prêts / Avances, Paiements, Fiche de paie, Télé-déclaration
