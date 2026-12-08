# Articles

> Articles · écran `catalogue-articles` · ancre de l'application : `index.html#art-articles`

## Objectif

Articles de l'existant (Type, Famille, Référence, Remplacement, Symbole, Désignation, Unité, Dimensions, Poids, Prix d'achat / vente / min / max, Récurrent, Périodicité, Nombre de périodes, Prorata, Fabricant, Code fournisseur, Garantie, Stock d'alerte, Promotion, Péremption, comptes) avec Gamme de prix et Aperçu.

## Composition de l'écran

- Gamme de prix : tranches de quantité (min, max) avec remise en % ou prix fixe ; appliquées à la saisie des lignes.
- Tableau : Réf. · Désignation · Famille · Unité · Stock réel · Réservé · Alerte · Prix de vente · Valeur stock · État · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Marchandise / Matière première / Produit / Service), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Gamme de prix, Aperçu de la fiche, Entrée en stock, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire assistant en 4 étapes (Identification → Prix → Stock et abonnement → Comptabilité), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Réf. | `ref` | code |
| Désignation | `nom` | texte |
| Famille | `famille` | texte |
| Unité | `unite` | texte |
| Stock réel | `_r` (calculée) | num |
| Réservé | `_re` (calculée) | num |
| Alerte | `alerte` | num |
| Prix de vente | `puv` | money |
| Valeur stock | `_t` (calculée) | money, total en pied |
| État | `_st` (calculée) | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Identification | Type d'article | `type` | select |  | Marchandise / Matière première / Produit / Service |
| Identification | Famille | `famille` | select |  | Référentiel (liste dynamique) |
| Identification | Référence | `ref` | text |  | Auto si vide |
| Identification | Référence de remplacement | `remplacement` | text |  |  |
| Identification | Symbole | `symbole` | text |  |  |
| Identification | Désignation | `nom` | text | Oui |  |
| Identification | Unité | `unite` | select |  | Référentiel (liste dynamique) |
| Identification | Dimensions (cm) | `dimensions` | text |  |  |
| Identification | Poids (kg) | `poids` | number |  |  |
| Identification | Fabricant | `fabricant` | text |  |  |
| Identification | Code fournisseur | `codeFsseur` | select |  | Référentiel (liste dynamique) |
| Identification | Garantie | `garantie` | number (mois) |  |  |
| Prix | Prix unitaire d'achat | `pua` | money |  |  |
| Prix | Prix unitaire de vente | `puv` | money | Oui |  |
| Prix | Prix minimal de vente | `pmin` | money |  |  |
| Prix | Prix maximal de vente | `pmax` | money |  |  |
| Prix | Promotion / solde | `promo` | select |  | Référentiel (liste dynamique) |
| Stock et abonnement | Stock d'alerte | `alerte` | number |  |  |
| Stock et abonnement | Se périme | `perime` | toggle |  |  |
| Stock et abonnement | Durée de stockage | `dureeStockage` | number (mois) |  | Affiché selon un autre champ |
| Stock et abonnement | Récurrent (abonnement) | `recurrent` | toggle |  |  |
| Stock et abonnement | Périodicité | `periodicite` | seg |  | Mois / Année · Affiché selon un autre champ |
| Stock et abonnement | Nombre de périodes | `nbPeriodes` | number |  | Affiché selon un autre champ |
| Stock et abonnement | Prorata | `prorata` | toggle |  | Affiché selon un autre champ |
| Comptabilité | Compte de stock | `compteStock` | text |  |  |
| Comptabilité | Compte de variation | `compteVariation` | text |  |  |
| Comptabilité | Compte de vente | `compteVente` | text |  |  |
| Comptabilité | Compte d'achat | `compteAchat` | text |  |  |

## Règles de gestion

- Référence unique.
- pmin ≤ puv ≤ pmax quand renseignés ; à la vente le prix saisi doit rester dans [pmin, pmax].
- Service : pas de stock.
- Récurrent : utilisable dans les contrats d'abonnement, facturé par période (avec prorata si coché).
- Stock réel = Σ lots ; réservé = commandes clients non livrées ; alerte quand réel ≤ seuil.
- Valeur de stock au coût moyen pondéré (prix d'achat des lots).

## Implémentation

- Models `Item(kind, family, ref, replacement_ref, symbol, label, unit, dims, weight_kg, purchase_price, sale_price, min_price, max_price, recurring, periodicity, periods, prorata, manufacturer, supplier, warranty_months, alert_qty, promotion, perishable, shelf_life_months, gl_stock, gl_variation, gl_sale, gl_purchase)` + `PriceTier(item, min_qty, max_qty, kind, rate, amount)`.

### Modèle Django (squelette)

```python
class Article(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Marchandise", "Marchandise"), ("Matière première", "Matière première"), ("Produit", "Produit"), ("Service", "Service")])
    famille = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Famille
    ref = models.CharField(max_length=120, blank=True, null=True)
    remplacement = models.CharField(max_length=120, blank=True, null=True)
    symbole = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    unite = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Unité
    dimensions = models.CharField(max_length=120, blank=True, null=True)
    poids = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    fabricant = models.CharField(max_length=120, blank=True, null=True)
    code_fsseur = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Code fournisseur
    garantie = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    pua = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    puv = models.DecimalField(max_digits=14, decimal_places=0)
    pmin = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    pmax = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    promo = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Promotion / solde
    alerte = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    perime = models.BooleanField(default=False)
    duree_stockage = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    recurrent = models.BooleanField(default=False)
    periodicite = models.CharField(max_length=40, choices=[("Mois", "Mois"), ("Année", "Année")])
    nb_periodes = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    prorata = models.BooleanField(default=False)
    compte_stock = models.CharField(max_length=120, blank=True, null=True)
    compte_variation = models.CharField(max_length=120, blank=True, null=True)
    compte_vente = models.CharField(max_length=120, blank=True, null=True)
    compte_achat = models.CharField(max_length=120, blank=True, null=True)
    status = FSMField(default="En stock", choices=[("En stock", "En stock"), ("Alerte", "Alerte"), ("Rupture", "Rupture"), ("Service", "Service")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/articles/?search=&status=&ordering=&page=
POST   /api/biz/articles/
GET    /api/biz/articles/{id}/
PATCH  /api/biz/articles/{id}/
DELETE /api/biz/articles/{id}/
POST   /api/biz/articles/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/art/art-articles/` (templates) ou Next.js `app/art/art-articles/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Familles, Unités, Promotions et soldes, Inventaire
- Mène vers : Inventaire, Factures, Point de vente
