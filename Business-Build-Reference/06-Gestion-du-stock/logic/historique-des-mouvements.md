# Historique

> Gestion du stock · écran `historique-des-mouvements` · ancre de l'application : `index.html#stock-historique`

## Objectif

Historique des mouvements de l'existant (Date, Référence, Local, Stock initial, Entrée, Sortie, Stock final, Marge, Détail).

## Composition de l'écran

- Tableau : Date · Réf. · Article · Magasin · Origine · Initial · Entrée · Sortie · Final · Marge · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Entrée manuelle / Sortie manuelle / Livraison / Retour / Vente comptoir / Facture directe / Transformation / Inventaire), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Date | `date` | date |
| Réf. | `ref` | code |
| Article | `_n` (calculée) | texte |
| Magasin | `magasin` | texte |
| Origine | `origine` | chip |
| Initial | `stockInit` | num |
| Entrée | `_e` (calculée) | num |
| Sortie | `_s` (calculée) | num |
| Final | `stockFinal` | num |
| Marge | `marge` | money, total en pied |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Détail | `detail` | textarea |  |  |

## Règles de gestion

- Marge (sorties de vente) = (prix de vente − coût du lot) × quantité.

## Implémentation

- `StockMovement(date, item, warehouse, location, direction, qty, unit_price, unit_cost, stock_before, stock_after, origin, document, margin, detail)`.

### Modèle Django (squelette)

```python
class Mvt(TimeStampedModel):
    detail = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/mvts/?search=&status=&ordering=&page=
POST   /api/biz/mvts/
GET    /api/biz/mvts/{id}/
PATCH  /api/biz/mvts/{id}/
DELETE /api/biz/mvts/{id}/
POST   /api/biz/mvts/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/stock/stock-historique/` (templates) ou Next.js `app/stock/stock-historique/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Inventaire, Livraisons et retours
- Mène vers : Stock
