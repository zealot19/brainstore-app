# Livraisons et retours

> Gestion du stock · écran `entrees-et-sorties` · ancre de l'application : `index.html#stock-mouvements`

## Objectif

Bons de livraison (stock) de l'existant : les mouvements Entrées / Sorties issus des documents.

## Composition de l'écran

- Tableau : Date · Document · Origine · Réf. · Article · Entrée · Sortie · Prix · Total · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Entrée / Sortie), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Date | `date` | date |
| Document | `doc` | code |
| Origine | `origine` | chip |
| Réf. | `ref` | code |
| Article | `_n` (calculée) | texte |
| Entrée | `_e` (calculée) | num |
| Sortie | `_s` (calculée) | num |
| Prix | `pu` | money |
| Total | `_t` (calculée) | money |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Détail | `detail` | textarea |  |  |

## Règles de gestion

- Lecture seule : un mouvement se corrige par un retour ou une régularisation d'inventaire.

## Implémentation

- Vue filtrée de `StockMovement` (origin ∈ delivery, return, counter sale, direct invoice).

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

- Route Django `/stock/stock-mouvements/` (templates) ou Next.js `app/stock/stock-mouvements/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Inventaire, Livraisons, Retours, Livraisons, Retours
- Mène vers : Historique
