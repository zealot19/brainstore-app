# Promotions et soldes

> Articles · écran `promotions-et-soldes` · ancre de l'application : `index.html#art-promos`

## Objectif

Promotions / Soldes de l'existant.

## Composition de l'écran

- Tableau : Type · Code · Remise · Période · État · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En cours / À venir / Terminée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Code | `code` | code |
| Remise | `remise` | texte |
| Période | `_p` (calculée) | texte |
| État | `_st` (calculée) | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type | `type` | seg |  | Promotion / Solde |
| — | Code | `code` | text | Oui |  |
| — | Remise | `remise` | number (%) | Oui |  |
| — | Date début | `debut` | date | Oui |  |
| — | Date fin | `fin` | date | Oui |  |

## Règles de gestion

- 0 < remise ≤ 90 %.
- Fin ≥ début.
- Appliquée automatiquement à la vente des articles rattachés pendant la période (non cumulable avec la gamme de prix : la plus favorable au client l'emporte).

## Implémentation

- Model `Promotion(kind, code, rate, start, end)`.

### Modèle Django (squelette)

```python
class Promo(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Promotion", "Promotion"), ("Solde", "Solde")])
    code = models.CharField(max_length=120)
    remise = models.DecimalField(max_digits=10, decimal_places=2)
    debut = models.DateField()
    fin = models.DateField()
    status = FSMField(default="En cours", choices=[("En cours", "En cours"), ("À venir", "À venir"), ("Terminée", "Terminée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/promos/?search=&status=&ordering=&page=
POST   /api/biz/promos/
GET    /api/biz/promos/{id}/
PATCH  /api/biz/promos/{id}/
DELETE /api/biz/promos/{id}/
POST   /api/biz/promos/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/art/art-promos/` (templates) ou Next.js `app/art/art-promos/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Articles, Point de vente
