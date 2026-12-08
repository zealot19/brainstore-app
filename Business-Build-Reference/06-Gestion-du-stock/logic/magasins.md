# Magasins

> Gestion du stock · écran `magasins` · ancre de l'application : `index.html#stock-magasins`

## Objectif

Magasins de l'existant (Edition Magasin, Gestionnaires).

## Composition de l'écran

- Tableau : Code · Nom · Agence · Responsable · Valeur du stock · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Nom | `nom` | texte |
| Agence | `agence` | texte |
| Responsable | `gestionnaire` | texte |
| Valeur du stock | `_v` (calculée) | money |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text |  |  |
| — | Nom | `nom` | text | Oui |  |
| — | Responsable | `gestionnaire` | select |  | Référentiel (liste dynamique) |
| — | Adresse | `adresse` | text |  |  |
| — | Gestionnaires | `gestionnaires` | chips |  | Référentiel (liste dynamique) |

## Règles de gestion

- Un magasin avec du stock ne peut pas être supprimé.

## Implémentation

- Model `Warehouse(code, name, branch, manager, address)` + managers.

### Modèle Django (squelette)

```python
class Magasin(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    gestionnaire = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Responsable
    adresse = models.CharField(max_length=120, blank=True, null=True)
    gestionnaires = models.ManyToManyField('Allowance', blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/magasins/?search=&status=&ordering=&page=
POST   /api/biz/magasins/
GET    /api/biz/magasins/{id}/
PATCH  /api/biz/magasins/{id}/
DELETE /api/biz/magasins/{id}/
POST   /api/biz/magasins/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/stock/stock-magasins/` (templates) ou Next.js `app/stock/stock-magasins/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Inventaire
