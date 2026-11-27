# Trajets

> Configuration · écran `trajets-et-escales` · ancre de l'application : `index.html#conf-trajets`

## Objectif

Lignes desservies ; les escales permettent de vendre des billets vers une destination intermédiaire.

## Composition de l'écran

- Tableau : Code · Libellé · Kilométrage · Escales · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Kilométrage | `km` | num |
| Escales | `escales` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Kilométrage | `km` | number (km) |  |  |
| — | Station de départ | `depart` | select |  | Référentiel (liste dynamique) |
| — | Station d'arrivée | `arrivee` | select |  | Référentiel (liste dynamique) |
| — | Escales (dans l'ordre de passage) | `escales` | chips |  | Référentiel (liste dynamique) |

## Règles de gestion

- Départ ≠ arrivée ; escales distinctes de départ et arrivée.
- L'ordre des escales détermine les tronçons vendables.

## Implémentation

- Model `Route(code, label, km, from_station, to_station)` + `RouteStop(route, station, order)`.

### Modèle Django (squelette)

```python
class Trajet(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    km = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    depart = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station de départ
    arrivee = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station d'arrivée
    escales = models.ManyToManyField('Allowance', blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/trajets/?search=&status=&ordering=&page=
POST   /api/bus/trajets/
GET    /api/bus/trajets/{id}/
PATCH  /api/bus/trajets/{id}/
DELETE /api/bus/trajets/{id}/
POST   /api/bus/trajets/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-trajets` (ou Next.js `app/conf/conf-trajets/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Stations
- Mène vers : Tarification, Planification
