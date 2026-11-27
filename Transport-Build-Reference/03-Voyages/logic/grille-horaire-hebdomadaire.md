# Planification

> Voyages · écran `grille-horaire-hebdomadaire` · ancre de l'application : `index.html#voy-planification`

## Objectif

Modèle de programmation ; « Générer » crée les voyages d'une période (bouton Générer de l'existant).

## Composition de l'écran

- Action « Générer les voyages » : Trajet, Catégorie, Plan (Tous), Date début, Date fin, Statut initial (Automatique / Manuel) → aperçu du nombre de voyages → création.
- Tableau : Trajet · Catégorie · Plan · Véhicule · Jours · Horaire · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau, Générer les voyages.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Trajet | `trajet` | code |
| Catégorie | `categorie` | chip |
| Plan | `charte` | texte |
| Véhicule | `vehicule` | texte |
| Jours | `jours` | texte |
| Horaire | `_h` (calculée) | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Trajet | `trajet` | select |  | Référentiel (liste dynamique) |
| — | Catégorie tarifaire | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Plan de bus | `charte` | select |  | Référentiel (liste dynamique) |
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) |
| — | Jours | `jours` | chips |  | Lundi / Mardi / Mercredi / Jeudi / Vendredi / Samedi / Dimanche |
| — | Heure de départ | `debut` | time | Oui |  |
| — | Heure d'arrivée | `fin` | time | Oui |  |
| — | Statut | `statut` | seg |  | Actif / Inactif |
| — | Personnels navigants | `personnels` | chips |  | Référentiel (liste dynamique) |

## Règles de gestion

- Au moins un jour.
- Arrivée < départ ⇒ arrivée le lendemain.
- Génération idempotente : pas de doublon (trajet, catégorie, date, heure).
- Statut Automatique : les voyages passent « Démarré » à l'heure de départ et « Arrivé » à l'heure d'arrivée (tâche planifiée) ; Manuel : actions humaines.

## Implémentation

- Model `ScheduleSlot(route, fare_class, seat_map, vehicle?, weekdays[], departs_at, arrives_at, status, crew M2M)`.
- POST /api/bus/schedule/generate {from, to, filters, auto_status} → {created, skipped}.

### Modèle Django (squelette)

```python
class Planning(TimeStampedModel):
    trajet = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trajet
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie tarifaire
    charte = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Plan de bus
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    jours = models.ManyToManyField('Allowance', blank=True)
    debut = models.CharField(max_length=120)
    fin = models.CharField(max_length=120)
    statut = models.CharField(max_length=40, choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    personnels = models.ManyToManyField('Allowance', blank=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/planning/?search=&status=&ordering=&page=
POST   /api/bus/planning/
GET    /api/bus/planning/{id}/
PATCH  /api/bus/planning/{id}/
DELETE /api/bus/planning/{id}/
POST   /api/bus/planning/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/voy/voy-planification` (ou Next.js `app/voy/voy-planification/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Personnels navigants, Trajets
- Mène vers : Voyages
