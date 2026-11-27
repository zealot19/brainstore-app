# Tarification

> Configuration · écran `grille-tarifaire` · ancre de l'application : `index.html#conf-tarifs`

## Objectif

Grille de prix utilisée par la vente.

## Composition de l'écran

- Tableau : Trajet · Départ · Destination · Catégorie · Type · Tarif · Transit · Actif · Actions.
- Barre d'outils : Rechercher, filtre segmenté (CLASS / VIP), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Trajet | `trajet` | code |
| Départ | `depart` | texte |
| Destination | `arrivee` | texte |
| Catégorie | `categorie` | chip |
| Type | `typeVoyage` | texte |
| Tarif | `tarif` | money |
| Transit | `transit` | money |
| Actif | `actif` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Trajet | `trajet` | select |  | Référentiel (liste dynamique) |
| — | Station départ | `depart` | select |  | Référentiel (liste dynamique) |
| — | Station arrivée | `arrivee` | select |  | Référentiel (liste dynamique) |
| — | Catégorie tarifaire | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Type de voyage | `typeVoyage` | seg |  | Aller simple / Aller-retour |
| — | Tarif | `tarif` | money | Oui |  |
| — | TVA | `tva` | number (%) |  |  |
| — | Frais de transit | `transit` | money |  |  |
| — | Actif | `actif` | toggle |  |  |

## Règles de gestion

- Unicité (trajet, départ, arrivée, catégorie, type) parmi les tarifs actifs.
- Tarif > 0. Prix TTC = tarif (la TVA est incluse ; montant HT = tarif / (1 + TVA)).
- Transit : supplément quand la destination est une escale.

## Implémentation

- Model `Fare(route, from_station, to_station, fare_class, trip_type, price, vat_rate, transit_fee, active)`.

### Modèle Django (squelette)

```python
class Tarif(TimeStampedModel):
    trajet = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trajet
    depart = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station départ
    arrivee = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station arrivée
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie tarifaire
    type_voyage = models.CharField(max_length=40, choices=[("Aller simple", "Aller simple"), ("Aller-retour", "Aller-retour")])
    tarif = models.DecimalField(max_digits=14, decimal_places=0)
    tva = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    transit = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    actif = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/tarifs/?search=&status=&ordering=&page=
POST   /api/bus/tarifs/
GET    /api/bus/tarifs/{id}/
PATCH  /api/bus/tarifs/{id}/
DELETE /api/bus/tarifs/{id}/
POST   /api/bus/tarifs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-tarifs` (ou Next.js `app/conf/conf-tarifs/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Stations, Catégories tarifaires, Trajets, Vente de billets
- Mène vers : Vente de billets
