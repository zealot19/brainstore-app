# Familles

> Articles · écran `familles-d-articles` · ancre de l'application : `index.html#art-familles`

## Objectif

Familles d'articles.

## Composition de l'écran

- Tableau : Code · Désignation · Articles · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `nom` | texte |
| Articles | `_n` (calculée) | num |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Désignation | `nom` | text | Oui |  |

## Règles de gestion

- Code unique ; non supprimable si utilisée.

## Implémentation

- Model `ItemFamily(code, label)`.

### Modèle Django (squelette)

```python
class Famille(TimeStampedModel):
    code = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/familles/?search=&status=&ordering=&page=
POST   /api/biz/familles/
GET    /api/biz/familles/{id}/
PATCH  /api/biz/familles/{id}/
DELETE /api/biz/familles/{id}/
POST   /api/biz/familles/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/art/art-familles/` (templates) ou Next.js `app/art/art-familles/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Articles
