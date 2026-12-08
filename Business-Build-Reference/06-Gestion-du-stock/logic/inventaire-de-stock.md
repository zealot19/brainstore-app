# Inventaire

> Gestion du stock · écran `inventaire-de-stock` · ancre de l'application : `index.html#stock-inventaire`

## Objectif

Inventaire de stock de l'existant (Ajouter, Retirer, Emballages, Articles périmés, Transformation de stock).

## Composition de l'écran

- Ajouter : article ou emballage, magasin, emplacement (créer ou ajouter au même), quantité, réservé, prix unitaire, dates de dépôt / péremption, motif, détail.
- Retirer : lot, quantité, motif (casse, perte, consommation interne, périmé).
- Transformation : article utilisé (quantité) → article produit (quantité), magasin, emplacement.
- Inventaire physique : saisie des quantités comptées par lot, écarts et régularisation.
- Tableau : Magasin · Emplacement · Réf. · Article · Dépôt · Péremption · Qté · Prix · Valeur · État · Actions.
- Barre d'outils : Rechercher, filtre segmenté (MAG1 / MAG2), Recharger, Nouveau, Ajouter, Retirer, Transformation, Inventaire physique.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Retirer de ce lot, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Magasin | `magasin` | code |
| Emplacement | `local` | texte |
| Réf. | `ref` | code |
| Article | `_n` (calculée) | texte |
| Dépôt | `dateDepot` | date |
| Péremption | `datePer` | date |
| Qté | `qte` | num |
| Prix | `pu` | money |
| Valeur | `_t` (calculée) | money, total en pied |
| État | `_st` (calculée) | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Emplacement | `local` | text |  |  |
| — | Date de péremption | `datePer` | date |  |  |

## Règles de gestion

- Sortie limitée au stock disponible (sauf stock négatif autorisé).
- Sorties en FIFO / péremption la plus proche d'abord (FEFO) pour les articles périssables.
- Chaque mouvement alimente l'historique (stock initial, entrée, sortie, stock final, marge).

## Implémentation

- Models `StockLot(item|packaging, warehouse, location, qty, reserved_qty, unit_cost, deposit_date, expiry_date)` + `StockMovement(…)`.

### Modèle Django (squelette)

```python
class Stock(TimeStampedModel):
    local = models.CharField(max_length=120, blank=True, null=True)
    date_per = models.DateField(blank=True, null=True)
    status = FSMField(default="Disponible", choices=[("Disponible", "Disponible"), ("Périmé", "Périmé"), ("Épuisé", "Épuisé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/stock/?search=&status=&ordering=&page=
POST   /api/biz/stock/
GET    /api/biz/stock/{id}/
PATCH  /api/biz/stock/{id}/
DELETE /api/biz/stock/{id}/
POST   /api/biz/stock/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/stock/stock-inventaire/` (templates) ou Next.js `app/stock/stock-inventaire/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Paramétrage, Articles, Emballages, Magasins, Point de vente
- Mène vers : Livraisons et retours, Historique, Articles
