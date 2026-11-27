# Absences

> Gestion des RH · écran `absences-et-permissions` · ancre de l'application : `index.html#rh-absences`

## Objectif

Enregistre les absences ; seules les absences Validées impactent la paie.

## Composition de l'écran

- Tableau : Début · Fin · Matricule · Nom · Motif · Justifiée · Payée · Jours · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Saisie / Validée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Valider, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Invalider, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Début | `debut` | date |
| Fin | `fin` | date |
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Motif | `motif` | texte |
| Justifiée | `justifie` | bool |
| Payée | `paye` | bool |
| Jours | `jours` | num |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Permission | `permission` | select |  | Référentiel (liste dynamique) |
| — | Date début | `debut` | date | Oui |  |
| — | Date fin | `fin` | date | Oui |  |
| — | Nb jours | `jours` | number |  |  |
| — | Imputer sur le congé | `conge` | toggle |  |  |
| — | Payée | `paye` | toggle |  |  |
| — | Justifiée | `justifie` | toggle |  |  |
| — | Motif | `motif` | text | Oui |  |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Saisie | **Validée** | — | — |
| Invalider | Validée | **Saisie** | — | — |

## Règles de gestion

- Choisir une permission ⇒ Payée = Oui, Justifiée = Oui, Nb jours proposé.
- Payée = Non ⇒ retenue = salaire de base / 30 × jours (ligne « Absence » au bulletin).
- Imputer sur le congé = Oui ⇒ jours déduits du solde de congé, salaire maintenu.
- Pas de chevauchement avec un congé validé.

## Implémentation

- Model `Absence(person, permission FK null, start, end, days, on_leave, paid, justified, reason, status)`.

### Modèle Django (squelette)

```python
class Absence(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    permission = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Permission
    debut = models.DateField()
    fin = models.DateField()
    jours = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    conge = models.BooleanField(default=False)
    paye = models.BooleanField(default=False)
    justifie = models.BooleanField(default=False)
    motif = models.CharField(max_length=120)
    commentaires = models.TextField(blank=True)
    status = FSMField(default="Saisie", choices=[("Saisie", "Saisie"), ("Validée", "Validée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Saisie"], target="Validée")
    def val(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["Validée"], target="Saisie")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/hr/absences/?search=&status=&ordering=&page=
POST   /api/hr/absences/
GET    /api/hr/absences/{id}/
PATCH  /api/hr/absences/{id}/
DELETE /api/hr/absences/{id}/
POST   /api/hr/absences/{id}/val/        # Valider
POST   /api/hr/absences/{id}/inv/        # Invalider
POST   /api/hr/absences/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-absences` (ou Next.js `app/rh/rh-absences/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Permissions, Fiche de présence
- Mène vers : Permissions, Salaires, Fiche de présence
