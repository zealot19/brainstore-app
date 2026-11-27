# Types de colis et bagages

> Configuration · écran `types-de-colis-et-bagages` · ancre de l'application : `index.html#conf-types-colis`

## Objectif

Grille de prix des colis et bagages.

## Composition de l'écran

- Tableau : Code · Libellé · S'applique à · Minimum · Maximum · Par défaut · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| S'applique à | `type` | chip |
| Minimum | `min` | money |
| Maximum | `max` | money |
| Par défaut | `defaut` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Type | `type` | seg |  | Tous / Colis / Bagage |
| — | Prix minimum | `min` | money |  |  |
| — | Prix maximum | `max` | money |  |  |
| — | Type par défaut | `defaut` | toggle |  |  |
| — | Prix modifiable au guichet | `editable` | toggle |  |  |
| — | Description | `description` | textarea |  |  |

## Règles de gestion

- Minimum ≤ maximum.
- À la saisie, le prix doit être dans [min, max] ; si « modifiable » = Non, le prix est fixé au minimum.
- Un seul type par défaut par catégorie (Colis / Bagage).

## Implémentation

- Model `ParcelType(code, label, applies_to, min_price, max_price, is_default, price_editable, description)`.

### Modèle Django (squelette)

```python
class Typescoli(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    type = models.CharField(max_length=40, choices=[("Tous", "Tous"), ("Colis", "Colis"), ("Bagage", "Bagage")])
    min = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    max = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    defaut = models.BooleanField(default=False)
    editable = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/typescolis/?search=&status=&ordering=&page=
POST   /api/bus/typescolis/
GET    /api/bus/typescolis/{id}/
PATCH  /api/bus/typescolis/{id}/
DELETE /api/bus/typescolis/{id}/
POST   /api/bus/typescolis/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-types-colis` (ou Next.js `app/conf/conf-types-colis/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Bagages, Colis
