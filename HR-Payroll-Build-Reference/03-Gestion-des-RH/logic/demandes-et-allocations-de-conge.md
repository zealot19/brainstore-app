# Congés

> Gestion des RH · écran `demandes-et-allocations-de-conge` · ancre de l'application : `index.html#rh-conges`

## Objectif

Cycle complet d'un congé : saisie → validation → paiement de l'allocation.

## Composition de l'écran

- Encart calculé : droit acquis, jours déjà pris, solde, allocation estimée.
- Actions : Valider, Rejeter (motif), Invalider, Marquer l'allocation payée.
- Sélection multiple : Valider / Invalider en masse.
- Tableau : Type · Matricule · Nom · Début · Fin · Jours · Allocation · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / Validé / Payé / Rejeté), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Valider, Rejeter, Invalider, Marquer l'allocation payée, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Invalider, Marquer l'allocation payée, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Début | `debut` | date |
| Fin | `fin` | date |
| Jours | `jours` | num |
| Allocation | `allocation` | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Type de congé | `type` | select |  | Congé annuel / Congé maternité / Congé maladie / Congé accident / Congé formation / Congé sans solde |
| — | Date début | `debut` | date | Oui |  |
| — | Date fin | `fin` | date | Oui |  |
| — | Nb jours | `jours` | number |  | Calculé (jours ouvrables). |
| — | Allocation | `allocation` | money |  | Calculée, modifiable. |
| — | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire / Élément de salaire |
| — | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Mois de paie | `mois` | select |  | Janvier / Février / Mars / Avril / Mai / Juin / Juillet / Août / Septembre / Octobre / Novembre / Décembre · Affiché selon un autre champ |
| — | Année | `annee` | select |  | 2025 / 2026 / 2027 · Affiché selon un autre champ |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | En attente | **Validé** | — | — |
| Rejeter | En attente | **Rejeté** | Motif : Motif du rejet | — |
| Invalider | Validé, Rejeté | **En attente** | — | — |
| Marquer l'allocation payée | Validé | **Payé** | Un paiement « Allocation congé » sera créé (ou la rubrique CONGE ajoutée au bulletin). | — |

## Règles de gestion

- Nb jours = jours ouvrables entre début et fin, hors Jours non-ouvrables et dimanches.
- Droit acquis (annuel) = Droit congé (1,5 j/mois) × mois de service depuis le mois de référence + majoration ancienneté (barème CONGE).
- Solde < jours demandés ⇒ avertissement (congé annuel uniquement).
- Allocation = (Σ assiette SALCONGE des 12 derniers mois / 12) × jours / 26 × Allocation %.
- Mode « Élément de salaire » ⇒ la rubrique CONGE est injectée dans le bulletin du mois choisi.
- Congé maternité : 14 semaines, allocation prise en charge CNPS (pas de paie).

## Implémentation

- Model `Leave(person, contract, kind, start, end, days, allowance, pay_mode, treasury, pay_month, status, comments)`; FSM En attente→Validé→Payé, En attente→Rejeté, Validé/Rejeté→En attente.
- Signal post-transition « Payé » : crée `Payment(type=Allocation congé)` ou `VariableItem(code=CONGE)`.

### Modèle Django (squelette)

```python
class Conge(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    type = models.CharField(max_length=40, choices=[("Congé annuel", "Congé annuel"), ("Congé maternité", "Congé maternité"), ("Congé maladie", "Congé maladie"), ("Congé accident", "Congé accident"), ("Congé formation", "Congé formation"), ("Congé sans solde", "Congé sans solde")])
    debut = models.DateField()
    fin = models.DateField()
    jours = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    allocation = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire"), ("Élément de salaire", "Élément de salaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    mois = models.CharField(max_length=40, choices=[("Janvier", "Janvier"), ("Février", "Février"), ("Mars", "Mars"), ("Avril", "Avril"), ("Mai", "Mai"), ("Juin", "Juin"), ("Juillet", "Juillet"), ("Août", "Août"), ("Septembre", "Septembre"), ("Octobre", "Octobre"), ("Novembre", "Novembre"), ("Décembre", "Décembre")])
    annee = models.CharField(max_length=40, choices=[("2025", "2025"), ("2026", "2026"), ("2027", "2027")])
    commentaires = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("Validé", "Validé"), ("Payé", "Payé"), ("Rejeté", "Rejeté")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="Validé")
    def val(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["En attente"], target="Rejeté")
    def rej(self, by, note=""):
        AuditLog.record(self, by, "Rejeter", note)

    @transition(field=status, source=["Validé", "Rejeté"], target="En attente")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)

    @transition(field=status, source=["Validé"], target="Payé")
    def pay(self, by, note=""):
        AuditLog.record(self, by, "Marquer l'allocation payée", note)
```

### API REST

```
GET    /api/hr/conges/?search=&status=&ordering=&page=
POST   /api/hr/conges/
GET    /api/hr/conges/{id}/
PATCH  /api/hr/conges/{id}/
DELETE /api/hr/conges/{id}/
POST   /api/hr/conges/{id}/val/        # Valider
POST   /api/hr/conges/{id}/rej/        # Rejeter
POST   /api/hr/conges/{id}/inv/        # Invalider
POST   /api/hr/conges/{id}/pay/        # Marquer l'allocation payée
POST   /api/hr/conges/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-conges` (ou Next.js `app/rh/rh-conges/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Paramétrage, Jours non-ouvrables, Fiche de présence
- Mène vers : Paiements, Salaires, Fiche de présence
