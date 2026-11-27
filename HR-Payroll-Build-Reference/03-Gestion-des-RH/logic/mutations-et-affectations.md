# Transferts

> Gestion des RH · écran `mutations-et-affectations` · ancre de l'application : `index.html#rh-transferts`

## Objectif

Change l'affectation géographique / organisationnelle d'un salarié.

## Composition de l'écran

- Tableau : Type · Matricule · Nom · Date · Agence d'arrivée · Département · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / Appliqué / Annulé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Valider et appliquer, Invalider, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider et appliquer, Invalider, Annuler, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Date | `date` | date |
| Agence d'arrivée | `agence` | texte |
| Département | `departement` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Type | `type` | select |  | Mutation / Affectation / Détachement |
| — | Date du transfert | `date` | date | Oui |  |
| — | Emploi du temps | `planning` | select |  | Référentiel (liste dynamique) |
| — | Agence | `agence` | select | Oui | Référentiel (liste dynamique) |
| — | Département | `departement` | select | Oui | Référentiel (liste dynamique) |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider et appliquer | En attente | **Appliqué** | L'agence et le département du contrat seront mis à jour. | `applyTransfer` |
| Invalider | Appliqué | **En attente** | — | `revertTransfer` |
| Annuler | En attente | **Annulé** | — | — |

## Règles de gestion

- Agence d'arrivée ≠ agence actuelle (sauf changement de département).
- Le bulletin du mois suivant porte la nouvelle agence (ventilation analytique).

## Implémentation

- Model `Transfer(person, contract, kind, date, schedule, branch, department, previous JSON, status)`.

### Modèle Django (squelette)

```python
class Transfert(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    type = models.CharField(max_length=40, choices=[("Mutation", "Mutation"), ("Affectation", "Affectation"), ("Détachement", "Détachement")])
    date = models.DateField()
    planning = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Emploi du temps
    agence = models.ForeignKey(..., on_delete=models.PROTECT)  # Agence
    departement = models.ForeignKey(..., on_delete=models.PROTECT)  # Département
    commentaires = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("Appliqué", "Appliqué"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="Appliqué")
    def apply(self, by, note=""):
        AuditLog.record(self, by, "Valider et appliquer", note)
        services.applyTransfer(self)

    @transition(field=status, source=["Appliqué"], target="En attente")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
        services.revertTransfer(self)

    @transition(field=status, source=["En attente"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
```

### API REST

```
GET    /api/hr/transferts/?search=&status=&ordering=&page=
POST   /api/hr/transferts/
GET    /api/hr/transferts/{id}/
PATCH  /api/hr/transferts/{id}/
DELETE /api/hr/transferts/{id}/
POST   /api/hr/transferts/{id}/apply/        # Valider et appliquer
POST   /api/hr/transferts/{id}/inv/        # Invalider
POST   /api/hr/transferts/{id}/cancel/        # Annuler
POST   /api/hr/transferts/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-transferts` (ou Next.js `app/rh/rh-transferts/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Personnel employé
- Mène vers : Personnel employé, Départements
