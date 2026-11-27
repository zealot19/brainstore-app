# Devises

> Configuration · écran `devises-et-taux-de-change` · ancre de l'application : `index.html#conf-devises`

## Objectif

Référentiel des devises (ventes en devise, conversions comptables).

## Composition de l'écran

- Tableau : Nom · Symbole · Taux (XAF) · Devise locale · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Nom | `nom` | texte |
| Symbole | `symbole` | code |
| Taux (XAF) | `taux` | num |
| Devise locale | `locale` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Nom de la devise | `nom` | text | Oui |  |
| — | Symbole / code ISO | `symbole` | text | Oui |  |
| — | Taux de change | `taux` | number (XAF) | Oui | Valeur d'une unité en devise locale. |
| — | Devise locale | `locale` | toggle |  |  |

## Règles de gestion

- Symbole unique (ISO 4217 recommandé).
- Une seule devise locale, taux = 1, non supprimable.
- Taux > 0 ; chaque modification est historisée (taux daté) pour les conversions passées.

## Implémentation

- Models `Currency(code, name, is_local)` + `ExchangeRate(currency, rate, valid_from)`.

### Modèle Django (squelette)

```python
class Devise(TimeStampedModel):
    nom = models.CharField(max_length=120)
    symbole = models.CharField(max_length=120)
    taux = models.DecimalField(max_digits=10, decimal_places=2)
    locale = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/admin/devises/?search=&status=&ordering=&page=
POST   /api/admin/devises/
GET    /api/admin/devises/{id}/
PATCH  /api/admin/devises/{id}/
DELETE /api/admin/devises/{id}/
POST   /api/admin/devises/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-devises` (ou Next.js `app/conf/conf-devises/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage
- Mène vers : Paramétrage
