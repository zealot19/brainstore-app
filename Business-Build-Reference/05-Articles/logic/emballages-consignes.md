# Emballages

> Articles · écran `emballages-consignes` · ancre de l'application : `index.html#art-emballages`

## Objectif

Emballages de l'existant (Récupérable / Non récupérable ; stock réel, consigné, retourné).

## Composition de l'écran

- Tableau : Réf. · Désignation · Type · Stock réel · Consignés · Prix · Valeur · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Récupérable / Non récupérable), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Réf. | `ref` | code |
| Désignation | `nom` | texte |
| Type | `type` | chip |
| Stock réel | `_r` (calculée) | num |
| Consignés | `_c` (calculée) | num |
| Prix | `prix` | money |
| Valeur | `_t` (calculée) | money |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type d'emballage | `type` | seg |  | Récupérable / Non récupérable |
| — | Famille | `famille` | select |  | Référentiel (liste dynamique) |
| — | Référence | `ref` | text |  |  |
| — | Désignation | `nom` | text | Oui |  |
| — | Unité | `unite` | select |  | Référentiel (liste dynamique) |
| — | Prix unitaire (consigne) | `prix` | money |  |  |
| — | Stock d'alerte | `alerte` | number |  |  |
| — | Fabricant | `fabricant` | text |  |  |
| — | Compte de stock | `compteStock` | text |  |  |

## Règles de gestion

- Sur un document, « Emballages consignés » : facturés en consigne, à restituer dans le délai de consignation ; « Emballages vendus » : facturés définitivement.
- Restitution : avoir « Emballages » qui rembourse la consigne.

## Implémentation

- Model `Packaging(kind, ref, label, unit, deposit_price, alert_qty, …)` + `PackagingMovement`.

### Modèle Django (squelette)

```python
class Emballage(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Récupérable", "Récupérable"), ("Non récupérable", "Non récupérable")])
    famille = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Famille
    ref = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    unite = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Unité
    prix = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    alerte = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    fabricant = models.CharField(max_length=120, blank=True, null=True)
    compte_stock = models.CharField(max_length=120, blank=True, null=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/emballages/?search=&status=&ordering=&page=
POST   /api/biz/emballages/
GET    /api/biz/emballages/{id}/
PATCH  /api/biz/emballages/{id}/
DELETE /api/biz/emballages/{id}/
POST   /api/biz/emballages/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/art/art-emballages/` (templates) ou Next.js `app/art/art-emballages/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Inventaire, Factures
