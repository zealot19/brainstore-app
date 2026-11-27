# Grades

> Configuration · écran `grades-du-personnel` · ancre de l'application : `index.html#conf-grades`

## Objectif

Échelle des grades (Apprentis → Cadres supérieurs).

## Composition de l'écran

- Tableau : Ordre · Libellé · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Ordre | `ordre` | num |
| Libellé | `libelle` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Libellé | `libelle` | text | Oui |  |
| — | Ordre | `ordre` | number | Oui |  |

## Règles de gestion

- Ordre unique, entier positif ; sert au tri et à distinguer Promotion (ordre ↑) de Rétrogradation (ordre ↓).

## Implémentation

- Model `Grade(label, order unique)`.

### Modèle Django (squelette)

```python
class Grade(TimeStampedModel):
    libelle = models.CharField(max_length=120)
    ordre = models.DecimalField(max_digits=10, decimal_places=2)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/grades/?search=&status=&ordering=&page=
POST   /api/hr/grades/
GET    /api/hr/grades/{id}/
PATCH  /api/hr/grades/{id}/
DELETE /api/hr/grades/{id}/
POST   /api/hr/grades/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-grades` (ou Next.js `app/conf/conf-grades/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Promotions
- Mène vers : Personnel employé, Promotions
