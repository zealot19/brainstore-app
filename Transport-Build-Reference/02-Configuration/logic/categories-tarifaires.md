# Catégories tarifaires

> Configuration · écran `categories-tarifaires` · ancre de l'application : `index.html#conf-categories`

## Objectif

Classes de service utilisées par les voyages et les tarifs.

## Composition de l'écran

- Tableau : Code · Libellé · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |

## Règles de gestion

- Code unique ; non supprimable si un tarif ou un voyage l'utilise.

## Implémentation

- Model `FareClass(code, label)`.

### Modèle Django (squelette)

```python
class Categorie(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/categories/?search=&status=&ordering=&page=
POST   /api/bus/categories/
GET    /api/bus/categories/{id}/
PATCH  /api/bus/categories/{id}/
DELETE /api/bus/categories/{id}/
POST   /api/bus/categories/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-categories` (ou Next.js `app/conf/conf-categories/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Tarification
