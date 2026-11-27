# Véhicules

> Configuration · écran `flotte-de-vehicules` · ancre de l'application : `index.html#conf-vehicules`

## Objectif

Référentiel de la flotte.

## Composition de l'écran

- Tableau : Immatriculation · Désignation · Marque · Plan · Partenaire · Documents · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En service / Hors service), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Mettre hors service, Remettre en service, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Remettre en service, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Immatriculation | `immat` | code |
| Désignation | `nom` | texte |
| Marque | `marque` | texte |
| Plan | `charte` | texte |
| Partenaire | `partenaire` | texte |
| Documents | `_doc` (calculée) | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | N° d'immatriculation | `immat` | text | Oui |  |
| — | Nom du véhicule | `nom` | text |  |  |
| — | Marque / modèle | `marque` | text |  |  |
| — | Type | `type` | select |  | Classique / VIP / Minibus / Camion |
| — | Carburant | `carburant` | seg |  | Diesel / Essence |
| — | Capacité réservoir | `reservoir` | number (L) |  |  |
| — | Partenaire (propriétaire) | `partenaire` | select |  | Référentiel (liste dynamique) |
| — | Plan de bus | `charte` | select |  | Référentiel (liste dynamique) |
| — | Taux retenu spécifique | `tauxRetenu` | number (%) |  |  |
| — | Statut | `statut` | seg |  | En service / Hors service |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Mettre hors service | En service | **Hors service** | Motif : Motif | — |
| Remettre en service | Hors service | **En service** | — | — |

## Règles de gestion

- Immatriculation unique.
- Un véhicule hors service ou avec un document obligatoire expiré (carte grise, assurance, visite technique) ne peut pas être affecté à un voyage.
- Le plan du véhicule devient le plan du voyage.

## Implémentation

- Model `Vehicle(plate, name, brand, kind, fuel, tank_l, partner, seat_map, retention_rate, status)`.

### Modèle Django (squelette)

```python
class Vehicule(TimeStampedModel):
    immat = models.CharField(max_length=120)
    nom = models.CharField(max_length=120, blank=True, null=True)
    marque = models.CharField(max_length=120, blank=True, null=True)
    type = models.CharField(max_length=40, choices=[("Classique", "Classique"), ("VIP", "VIP"), ("Minibus", "Minibus"), ("Camion", "Camion")])
    carburant = models.CharField(max_length=40, choices=[("Diesel", "Diesel"), ("Essence", "Essence")])
    reservoir = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    partenaire = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Partenaire (propriétaire)
    charte = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Plan de bus
    taux_retenu = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    statut = models.CharField(max_length=40, choices=[("En service", "En service"), ("Hors service", "Hors service")])
    status = FSMField(default="En service", choices=[("En service", "En service"), ("Hors service", "Hors service")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En service"], target="Hors service")
    def off(self, by, note=""):
        AuditLog.record(self, by, "Mettre hors service", note)

    @transition(field=status, source=["Hors service"], target="En service")
    def on(self, by, note=""):
        AuditLog.record(self, by, "Remettre en service", note)
```

### API REST

```
GET    /api/bus/vehicules/?search=&status=&ordering=&page=
POST   /api/bus/vehicules/
GET    /api/bus/vehicules/{id}/
PATCH  /api/bus/vehicules/{id}/
DELETE /api/bus/vehicules/{id}/
POST   /api/bus/vehicules/{id}/off/        # Mettre hors service
POST   /api/bus/vehicules/{id}/on/        # Remettre en service
POST   /api/bus/vehicules/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-vehicules` (ou Next.js `app/conf/conf-vehicules/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Plans des bus, Partenaires, Documents, Pannes
- Mène vers : Documents, Pannes, Voyages
