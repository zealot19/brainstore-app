# Pannes

> Configuration · écran `pannes-et-maintenance` · ancre de l'application : `index.html#conf-pannes`

## Objectif

Historique des pannes ; le coût passe en Trésorerie › Dépenses tiers (groupe Véhicule, opération Réparation).

## Composition de l'écran

- Tableau : Véhicule · Description · Diagnostic · Dépannage · État · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Non traitée / Traitée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Marquer traitée, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Marquer traitée, Invalider, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Véhicule | `vehicule` | code |
| Description | `description` | texte |
| Diagnostic | `diagnostic` | date |
| Dépannage | `depannage` | date |
| État | `etat` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) |
| — | Date de diagnostic | `diagnostic` | date | Oui |  |
| — | Date de dépannage | `depannage` | date |  |  |
| — | Description de la panne | `description` | textarea | Oui |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Marquer traitée | Non traitée | **Traitée** | — | `fixDate` |
| Invalider | Traitée | **Non traitée** | — | — |

## Règles de gestion

- Dépannage ≥ diagnostic.
- Option : panne non traitée ⇒ véhicule proposé hors service.

## Implémentation

- Model `Breakdown(vehicle, diagnosed_on, fixed_on, status, description)`.

### Modèle Django (squelette)

```python
class Panne(TimeStampedModel):
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    diagnostic = models.DateField()
    depannage = models.DateField(blank=True, null=True)
    description = models.TextField(blank=True)
    status = FSMField(default="Non traitée", choices=[("Non traitée", "Non traitée"), ("Traitée", "Traitée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Non traitée"], target="Traitée")
    def fix(self, by, note=""):
        AuditLog.record(self, by, "Marquer traitée", note)
        services.fixDate(self)

    @transition(field=status, source=["Traitée"], target="Non traitée")
    def reopen(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/bus/pannes/?search=&status=&ordering=&page=
POST   /api/bus/pannes/
GET    /api/bus/pannes/{id}/
PATCH  /api/bus/pannes/{id}/
DELETE /api/bus/pannes/{id}/
POST   /api/bus/pannes/{id}/fix/        # Marquer traitée
POST   /api/bus/pannes/{id}/reopen/        # Invalider
POST   /api/bus/pannes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-pannes` (ou Next.js `app/conf/conf-pannes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Véhicules
- Mène vers : Véhicules, Opérations
