# Permissions

> Configuration · écran `permissions-exceptionnelles` · ancre de l'application : `index.html#conf-permissions`

## Objectif

Liste des permissions exceptionnelles proposées dans le formulaire d'absence.

## Composition de l'écran

- Tableau : Libellé · Nb jours · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Libellé | `libelle` | texte |
| Nb jours | `nbJours` | num |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Libellé | `libelle` | text | Oui |  |
| — | Nombre de jours | `nbJours` | number | Oui |  |

## Règles de gestion

- Une absence liée à une permission est Payée et Justifiée par défaut.
- Nb jours de l'absence ≤ Nb jours de la permission (sinon avertissement).

## Implémentation

- Model `LeavePermission(label, days)`.

### Modèle Django (squelette)

```python
class Permission(TimeStampedModel):
    libelle = models.CharField(max_length=120)
    nb_jours = models.DecimalField(max_digits=10, decimal_places=2)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/permissions/?search=&status=&ordering=&page=
POST   /api/hr/permissions/
GET    /api/hr/permissions/{id}/
PATCH  /api/hr/permissions/{id}/
DELETE /api/hr/permissions/{id}/
POST   /api/hr/permissions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-permissions` (ou Next.js `app/conf/conf-permissions/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Absences
- Mène vers : Absences
