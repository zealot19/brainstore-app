# Unités

> Articles · écran `unites-de-mesure` · ancre de l'application : `index.html#art-unites`

## Objectif

Unités d'article.

## Composition de l'écran

- Tableau : Code · Désignation · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `nom` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Désignation | `nom` | text | Oui |  |

## Règles de gestion

- Code unique.

## Implémentation

- Model `Unit(code, label)`.

### Modèle Django (squelette)

```python
class Unite(TimeStampedModel):
    code = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/unites/?search=&status=&ordering=&page=
POST   /api/biz/unites/
GET    /api/biz/unites/{id}/
PATCH  /api/biz/unites/{id}/
DELETE /api/biz/unites/{id}/
POST   /api/biz/unites/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/art/art-unites/` (templates) ou Next.js `app/art/art-unites/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Articles
