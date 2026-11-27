# Stations

> Configuration · écran `stations-et-gares` · ancre de l'application : `index.html#conf-stations`

## Objectif

Référentiel des arrêts (départ, arrivée, escales).

## Composition de l'écran

- Tableau : Code · Libellé · Agence · GPS · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Agence | `agence` | texte |
| GPS | `_gps` (calculée) | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Latitude | `latitude` | number |  |  |
| — | Longitude | `longitude` | number |  |  |
| — | Adresse | `adresse` | textarea |  |  |

## Règles de gestion

- Code unique.
- Latitude ∈ [-90, 90], longitude ∈ [-180, 180].
- Station utilisée par un trajet : non supprimable.

## Implémentation

- Model `Station(branch, code, label, lat, lng, address)`.

### Modèle Django (squelette)

```python
class Station(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    latitude = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    longitude = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    adresse = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/stations/?search=&status=&ordering=&page=
POST   /api/bus/stations/
GET    /api/bus/stations/{id}/
PATCH  /api/bus/stations/{id}/
DELETE /api/bus/stations/{id}/
POST   /api/bus/stations/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-stations` (ou Next.js `app/conf/conf-stations/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Trajets, Tarification
