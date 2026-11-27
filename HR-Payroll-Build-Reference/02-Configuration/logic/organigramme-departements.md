# Départements

> Configuration · écran `organigramme-departements` · ancre de l'application : `index.html#conf-departements`

## Objectif

Référentiel hiérarchique des départements utilisés dans les contrats, transferts et rapports.

## Composition de l'écran

- Tableau : Code · Nom du département · Rattaché à · Effectif · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Nom du département | `nom` | texte |
| Rattaché à | `parent` | texte |
| Effectif | `_eff` (calculée) | num |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Département hiérarchique parent | `parent` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Nom du département | `nom` | text | Oui |  |

## Règles de gestion

- Code unique, majuscules, 2–12 caractères.
- Un département ne peut pas être son propre parent ni créer de cycle.
- Suppression interdite si un contrat En cours y est rattaché (proposer la réaffectation).

## Implémentation

- Model `Department(code, name, parent self-FK null)`; arbre via django-mptt ou CTE récursive.
- Colonne Effectif = COUNT(contrats actifs) annotée dans le queryset.

### Modèle Django (squelette)

```python
class Departement(TimeStampedModel):
    parent = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Département hiérarchique parent
    code = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/departements/?search=&status=&ordering=&page=
POST   /api/hr/departements/
GET    /api/hr/departements/{id}/
PATCH  /api/hr/departements/{id}/
DELETE /api/hr/departements/{id}/
POST   /api/hr/departements/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-departements` (ou Next.js `app/conf/conf-departements/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Transferts
- Mène vers : Postes, Personnel employé
