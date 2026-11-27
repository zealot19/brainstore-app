# Personnel employé

> Gestion des RH · écran `contrats-du-personnel-employe` · ancre de l'application : `index.html#rh-personnel-employe`

## Objectif

Le contrat porte tout ce qui sert à la paie : poste, agence, catégorie, salaire de base, mode de paiement, avantages permanents.

## Composition de l'écran

- Assistant 4 étapes : Présentation, Classement, Rémunération, Avantages (lignes rubrique + montant).
- Encart calculé : brut estimé, minimum catégoriel, conformité.
- Actions : Suspendre, Lever la suspension, Arrêter (motif), Invalider l'arrêt, Joindre un document, Historique, Détail.
- Tableau : Type · Matricule · Nom et prénom · Début · Fin · Poste · Agence · Salaire de base · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En cours / Suspendu / Arrêté), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Ouvrir le dossier, Joindre un document, Historique du personnel, Suspendre le contrat, Lever la suspension, Arrêter le contrat, Invalider l'arrêt, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Lever la suspension, Invalider l'arrêt, Supprimer.
- Formulaire assistant en 4 étapes (Présentation → Classement → Rémunération → Avantages), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Matricule | `matricule` | code |
| Nom et prénom | `_nom` | person |
| Début | `debut` | date |
| Fin | `fin` | date |
| Poste | `poste` | texte |
| Agence | `agence` | texte |
| Salaire de base | `salaireBase` | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Présentation | Personnel | `matricule` | select | Oui | Référentiel (liste dynamique) |
| Présentation | Type de contrat | `type` | select | Oui | Référentiel (liste dynamique) |
| Présentation | Grade | `grade` | select |  | Référentiel (liste dynamique) |
| Présentation | Date d'embauche | `dateEmbauche` | date | Oui |  |
| Présentation | Début du contrat | `debut` | date | Oui |  |
| Présentation | Fin de période d'essai | `finEssai` | date |  |  |
| Présentation | Fin du contrat | `fin` | date |  | Affiché selon un autre champ |
| Présentation | En retraite | `retraite` | toggle |  |  |
| Présentation | Droit congé | `droitConge` | number (j/mois) |  |  |
| Présentation | Allocation congé | `allocation` | number (%) |  |  |
| Classement | Agence | `agence` | select | Oui | Référentiel (liste dynamique) |
| Classement | Département | `departement` | select | Oui | Référentiel (liste dynamique) |
| Classement | Poste | `poste` | select | Oui | Référentiel (liste dynamique) |
| Classement | Emploi du temps | `planning` | select |  | Référentiel (liste dynamique) |
| Rémunération | Rémunération | `remuneration` | select |  | Salaire horaire / Salaire journalier / Salaire hebdomadaire / Salaire mensuel / Salaire à la tâche |
| Rémunération | Catégorie | `categorie` | select |  | Référentiel (liste dynamique) |
| Rémunération | Salaire de base | `salaireBase` | money | Oui |  |
| Rémunération | Taux mensuel (heures) | `tauxMensuel` | number |  |  |
| Rémunération | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire |
| Rémunération | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| Rémunération | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| Avantages | Avantages permanents du contrat | `avantages` | lines |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Suspendre le contrat | En cours | **Suspendu** | Le salarié sera exclu de la prochaine paie. | — |
| Lever la suspension | Suspendu | **En cours** | — | — |
| Arrêter le contrat | En cours, Suspendu | **Arrêté** | Fin définitive du contrat. Un solde de tout compte sera proposé. | — |
| Invalider l'arrêt | Arrêté | **En cours** | — | — |

## Règles de gestion

- Un seul contrat En cours par personne.
- Salaire de base ≥ minimum de la catégorie (grille) sinon blocage si Paramétrage › Grille = Oui.
- CDI ⇒ pas de date de fin ; CDD ⇒ fin obligatoire et ≤ 2 ans.
- Période d'essai : fin d'essai ≤ début + 6 mois (cadres) / 1 mois (ouvriers) — paramétrable.
- Arrêt ⇒ calcul du solde de tout compte : salaire au prorata + congés non pris + indemnité (barème INDLIC selon motif).
- Statuts : En cours → Suspendu ↔ En cours ; En cours/Suspendu → Arrêté ; Arrêté → En cours (invalider, si aucune paie clôturée après l'arrêt).

## Implémentation

- Model `Contract(person FK, type FK, grade FK, hired_at, start, trial_end, end, retired, leave_rate, leave_alloc_pct, branch FK, department FK, position FK, schedule FK, pay_kind, category FK, base_salary, monthly_hours, pay_mode, bank FK, cash FK, status, stop_reason)` + `ContractAllowance(contract, allowance, amount)`.
- Transitions via django-fsm ; chaque transition écrit un `ContractEvent` (audit).

### Modèle Django (squelette)

```python
class Contrat(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personnel
    type = models.ForeignKey(..., on_delete=models.PROTECT)  # Type de contrat
    grade = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Grade
    date_embauche = models.DateField()
    debut = models.DateField()
    fin_essai = models.DateField(blank=True, null=True)
    fin = models.DateField(blank=True, null=True)
    retraite = models.BooleanField(default=False)
    droit_conge = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    allocation = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    agence = models.ForeignKey(..., on_delete=models.PROTECT)  # Agence
    departement = models.ForeignKey(..., on_delete=models.PROTECT)  # Département
    poste = models.ForeignKey(..., on_delete=models.PROTECT)  # Poste
    planning = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Emploi du temps
    remuneration = models.CharField(max_length=40, choices=[("Salaire horaire", "Salaire horaire"), ("Salaire journalier", "Salaire journalier"), ("Salaire hebdomadaire", "Salaire hebdomadaire"), ("Salaire mensuel", "Salaire mensuel"), ("Salaire à la tâche", "Salaire à la tâche")])
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie
    salaire_base = models.DecimalField(max_digits=14, decimal_places=0)
    taux_mensuel = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    avantages = # -> ContractAllowance(contract, allowance, amount) inline model
    status = FSMField(default="En cours", choices=[("En cours", "En cours"), ("Suspendu", "Suspendu"), ("Arrêté", "Arrêté")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En cours"], target="Suspendu")
    def susp(self, by, note=""):
        AuditLog.record(self, by, "Suspendre le contrat", note)

    @transition(field=status, source=["Suspendu"], target="En cours")
    def react(self, by, note=""):
        AuditLog.record(self, by, "Lever la suspension", note)

    @transition(field=status, source=["En cours", "Suspendu"], target="Arrêté")
    def stop(self, by, note=""):
        AuditLog.record(self, by, "Arrêter le contrat", note)

    @transition(field=status, source=["Arrêté"], target="En cours")
    def reopen(self, by, note=""):
        AuditLog.record(self, by, "Invalider l'arrêt", note)
```

### API REST

```
GET    /api/hr/contrats/?search=&status=&ordering=&page=
POST   /api/hr/contrats/
GET    /api/hr/contrats/{id}/
PATCH  /api/hr/contrats/{id}/
DELETE /api/hr/contrats/{id}/
POST   /api/hr/contrats/{id}/susp/        # Suspendre le contrat
POST   /api/hr/contrats/{id}/react/        # Lever la suspension
POST   /api/hr/contrats/{id}/stop/        # Arrêter le contrat
POST   /api/hr/contrats/{id}/reopen/        # Invalider l'arrêt
POST   /api/hr/contrats/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-personnel-employe` (ou Next.js `app/rh/rh-personnel-employe/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Départements, Postes, Grades, Types de contrat, Personnel, Dossier salarié, Promotions, Transferts, Liste du personnel
- Mène vers : Dossier salarié, Promotions, Transferts, Éléments de paie, Salaires
