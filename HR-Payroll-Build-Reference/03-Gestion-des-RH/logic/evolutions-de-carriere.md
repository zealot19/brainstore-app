# Promotions

> Gestion des RH · écran `evolutions-de-carriere` · ancre de l'application : `index.html#rh-promotions`

## Objectif

Change le classement et la rémunération d'un contrat à une date d'effet, avec historique.

## Composition de l'écran

- Tableau : Type · Matricule · Nom · Date d'effet · Nouveau poste · Catégorie · Salaire · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / Appliquée / Annulée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Valider et appliquer, Invalider, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider et appliquer, Invalider, Annuler, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Date d'effet | `date` | date |
| Nouveau poste | `poste` | texte |
| Catégorie | `categorie` | texte |
| Salaire | `salaireBase` | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Type | `type` | select |  | Promotion / Rétrogradation / Intérim / Rotation / Reclassement |
| — | Date d'effet | `date` | date | Oui |  |
| — | Emploi du temps | `planning` | select |  | Référentiel (liste dynamique) |
| — | Poste | `poste` | select | Oui | Référentiel (liste dynamique) |
| — | Grade | `grade` | select |  | Référentiel (liste dynamique) |
| — | Rémunération | `remuneration` | select |  | Salaire mensuel / Salaire horaire / Salaire journalier |
| — | Catégorie | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Nouveau salaire de base | `salaireBase` | money | Oui |  |
| — | Taux mensuel | `tauxMensuel` | number |  |  |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider et appliquer | En attente | **Appliquée** | Le contrat sera mis à jour (poste, grade, catégorie, salaire). | `applyPromo` |
| Invalider | Appliquée | **En attente** | — | `revertPromo` |
| Annuler | En attente | **Annulée** | — | — |

## Règles de gestion

- Le formulaire est pré-rempli avec la situation actuelle du contrat ; l'encart montre l'avant/après et l'écart salarial.
- Rétrogradation : grade d'ordre inférieur obligatoire.
- « Valider et appliquer » écrit les nouvelles valeurs dans le contrat et conserve les anciennes dans la promotion (pour Invalider).
- Date d'effet dans une période de paie clôturée ⇒ interdit.

## Implémentation

- Model `CareerMove(person, contract, kind, effective_at, schedule, position, grade, pay_kind, category, base_salary, monthly_hours, previous JSON, status)`.

### Modèle Django (squelette)

```python
class Promotion(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    type = models.CharField(max_length=40, choices=[("Promotion", "Promotion"), ("Rétrogradation", "Rétrogradation"), ("Intérim", "Intérim"), ("Rotation", "Rotation"), ("Reclassement", "Reclassement")])
    date = models.DateField()
    planning = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Emploi du temps
    poste = models.ForeignKey(..., on_delete=models.PROTECT)  # Poste
    grade = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Grade
    remuneration = models.CharField(max_length=40, choices=[("Salaire mensuel", "Salaire mensuel"), ("Salaire horaire", "Salaire horaire"), ("Salaire journalier", "Salaire journalier")])
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie
    salaire_base = models.DecimalField(max_digits=14, decimal_places=0)
    taux_mensuel = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    commentaires = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("Appliquée", "Appliquée"), ("Annulée", "Annulée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="Appliquée")
    def apply(self, by, note=""):
        AuditLog.record(self, by, "Valider et appliquer", note)
        services.applyPromo(self)

    @transition(field=status, source=["Appliquée"], target="En attente")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
        services.revertPromo(self)

    @transition(field=status, source=["En attente"], target="Annulée")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
```

### API REST

```
GET    /api/hr/promotions/?search=&status=&ordering=&page=
POST   /api/hr/promotions/
GET    /api/hr/promotions/{id}/
PATCH  /api/hr/promotions/{id}/
DELETE /api/hr/promotions/{id}/
POST   /api/hr/promotions/{id}/apply/        # Valider et appliquer
POST   /api/hr/promotions/{id}/inv/        # Invalider
POST   /api/hr/promotions/{id}/cancel/        # Annuler
POST   /api/hr/promotions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-promotions` (ou Next.js `app/rh/rh-promotions/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Postes, Grades, Personnel employé
- Mène vers : Personnel employé, Postes, Grades
