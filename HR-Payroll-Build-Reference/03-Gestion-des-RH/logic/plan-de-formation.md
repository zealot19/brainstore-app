# Formations

> Gestion des RH · écran `plan-de-formation` · ancre de l'application : `index.html#rh-formations`

## Objectif

Plan et historique de formation par salarié.

## Composition de l'écran

- Tableau : Type · Matricule · Nom · Début · Fin · Intitulé · Frais · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Planifiée / En cours / Terminée / Annulée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Démarrer, Valider la fin, Invalider, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Démarrer, Valider la fin, Invalider, Annuler, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Début | `debut` | date |
| Fin | `fin` | date |
| Intitulé | `intitule` | texte |
| Frais | `frais` | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Type | `type` | seg |  | Formation interne / Formation externe |
| — | Date début | `debut` | date | Oui |  |
| — | Date fin | `fin` | date | Oui |  |
| — | Frais de formation | `frais` | money |  |  |
| — | Intitulé de la formation | `intitule` | text | Oui |  |
| — | Formateur | `formateur` | text |  |  |
| — | Contact | `contact` | text |  |  |
| — | Certificat | `certificat` | toggle |  |  |
| — | Lieu de formation | `lieu` | text |  |  |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Démarrer | Planifiée | **En cours** | — | — |
| Valider la fin | En cours | **Terminée** | — | — |
| Invalider | En cours, Terminée | **Planifiée** | — | — |
| Annuler | Planifiée | **Annulée** | — | — |

## Règles de gestion

- Frais > 0 ⇒ paiement « Frais de formation » proposé à la validation.
- Formation externe : formateur obligatoire.

## Implémentation

- Model `Training(person, kind, start, end, title, trainer, contact, fees, certificate, place, status)`.

### Modèle Django (squelette)

```python
class Formation(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    type = models.CharField(max_length=40, choices=[("Formation interne", "Formation interne"), ("Formation externe", "Formation externe")])
    debut = models.DateField()
    fin = models.DateField()
    frais = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    intitule = models.CharField(max_length=120)
    formateur = models.CharField(max_length=120, blank=True, null=True)
    contact = models.CharField(max_length=120, blank=True, null=True)
    certificat = models.BooleanField(default=False)
    lieu = models.CharField(max_length=120, blank=True, null=True)
    commentaires = models.TextField(blank=True)
    status = FSMField(default="Planifiée", choices=[("Planifiée", "Planifiée"), ("En cours", "En cours"), ("Terminée", "Terminée"), ("Annulée", "Annulée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Planifiée"], target="En cours")
    def start(self, by, note=""):
        AuditLog.record(self, by, "Démarrer", note)

    @transition(field=status, source=["En cours"], target="Terminée")
    def end(self, by, note=""):
        AuditLog.record(self, by, "Valider la fin", note)

    @transition(field=status, source=["En cours", "Terminée"], target="Planifiée")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)

    @transition(field=status, source=["Planifiée"], target="Annulée")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
```

### API REST

```
GET    /api/hr/formations/?search=&status=&ordering=&page=
POST   /api/hr/formations/
GET    /api/hr/formations/{id}/
PATCH  /api/hr/formations/{id}/
DELETE /api/hr/formations/{id}/
POST   /api/hr/formations/{id}/start/        # Démarrer
POST   /api/hr/formations/{id}/end/        # Valider la fin
POST   /api/hr/formations/{id}/inv/        # Invalider
POST   /api/hr/formations/{id}/cancel/        # Annuler
POST   /api/hr/formations/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-formations` (ou Next.js `app/rh/rh-formations/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Paiements, Fiche de présence
