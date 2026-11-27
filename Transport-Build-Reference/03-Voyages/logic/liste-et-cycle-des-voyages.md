# Voyages

> Voyages · écran `liste-et-cycle-des-voyages` · ancre de l'application : `index.html#voy-voyages`

## Objectif

Cycle de vie complet d'un voyage. Les « modes » de l'existant (Création, Édition, Arrêts, Contrôle, Afficher tout) deviennent des filtres de statut et des actions.

## Composition de l'écran

- Colonnes : N° voyage, Code, Trajet, Catégorie, Véhicule, Départ, Remplissage (barre places vendues / en vente), Statut ; compteurs billets / bagages / colis par ligne.
- Barre d'actions de masse (sélection) : Mettre en attente, Démarrer, Suspendre, Terminer, Annuler.
- Menu ••• : Bilan du voyage (recettes, dépenses, commission, net), Manifeste, Plan de salle, Transbordement, Retardataires, Libérer les sièges, Voir les billets, plus les transitions.
- Archives : voyages arrivés ou annulés au-delà du délai d'archivage.
- Tableau : N° voyage · Code · Trajet · Cat. · Véhicule · Départ · Remplissage · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / En retard / Démarré / Arrivé / Suspendu / Annulé), Recharger, Nouveau, Générer.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Bilan du voyage, Manifeste passagers, Plan de salle, Transbordement, Retardataires / non-partants, Libérer les sièges non payés, Voir les billets, Mettre en attente, Mettre en retard, Démarrer, Suspendre, Terminer (arrivé), Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Mettre en attente, Démarrer, Terminer (arrivé), Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° voyage | `numero` | code |
| Code | `code` | texte |
| Trajet | `trajet` | code |
| Cat. | `categorie` | chip |
| Véhicule | `vehicule` | texte |
| Départ | `depart` | datetime |
| Remplissage | `_rem` | fill |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Trajet | `trajet` | select | Oui | Référentiel (liste dynamique) |
| — | Catégorie tarifaire | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Plan de bus | `charte` | select |  | Référentiel (liste dynamique) |
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) |
| — | Date de départ | `dateDepart` | date | Oui |  |
| — | Heure de départ | `heureDepart` | time | Oui |  |
| — | Date d'arrivée | `dateArrivee` | date |  |  |
| — | Heure d'arrivée | `heureArrivee` | time |  |  |
| — | Code | `code` | text |  | Auto : 07H00YDE181126 |
| — | Taux retenu | `tauxRetenu` | number (%) |  |  |
| — | Statut | `statutMode` | seg |  | Automatique / Manuel |
| — | Frais de route | `fraisRoute` | seg |  | Automatique / Manuel |
| — | Caisse des frais de route | `caisseFrais` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Places mises en vente | `enVente` | number |  |  |
| — | Réservations autorisées | `resaMax` | number |  |  |
| — | Places bloquées | `bloquees` | number |  |  |
| — | Attribution des places | `attribution` | seg |  | Manuel / Automatique |
| — | Personnels navigants | `personnels` | chips |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Mettre en attente | En retard, Suspendu | **En attente** | — | — |
| Mettre en retard | En attente | **En retard** | Motif : Retard estimé et motif (ex. 30 min, panne) | — |
| Démarrer | En attente, En retard | **Démarré** | Le voyage part : la vente est fermée, les non-partants sont constatés, les frais de route sont validés. | `tripStart` |
| Suspendre | En attente, En retard, Démarré | **Suspendu** | Motif : Motif de la suspension | — |
| Terminer (arrivé) | Démarré | **Arrivé** | Le voyage est arrivé : les colis passent « En attente de réception » à destination. | `tripArrive` |
| Annuler | En attente, En retard, Suspendu | **Annulé** | Motif : Motif de l'annulation | `tripCancel` |

## Règles de gestion

- N° voyage = format du Paramétrage (BTA1068/26) ; Code auto = HHhMM + destination + JJMMAA (+ VIP).
- Véhicule : en service, documents à jour, non affecté à un voyage qui chevauche.
- Places en vente ≤ sièges du plan − places bloquées.
- Démarrer : interdit si le contrôle avant départ est « Non conforme » ; ferme la vente ; les billets non embarqués deviennent « Non-partant ».
- Annuler : tous les billets du voyage passent « À rembourser » ou « À reporter » ; SMS automatique si activé.
- Suspendre en route : les colis et bagages restent rattachés ; transbordement possible.
- Supprimer : seulement si aucun billet, bagage ou colis.

## Implémentation

- Model `Trip(number, code, route, fare_class, seat_map_snapshot JSONB, vehicle, departs_at, arrives_at, status, status_mode, road_fee_mode, seats_on_sale, reservations_allowed, seats_blocked, seat_assignment, retention_rate, crew M2M)`.
- FSM django-fsm ; tâche planifiée pour le mode automatique.

### Modèle Django (squelette)

```python
class Voyage(TimeStampedModel):
    trajet = models.ForeignKey(..., on_delete=models.PROTECT)  # Trajet
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie tarifaire
    charte = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Plan de bus
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    date_depart = models.DateField()
    heure_depart = models.CharField(max_length=120)
    date_arrivee = models.DateField(blank=True, null=True)
    heure_arrivee = models.CharField(max_length=120, blank=True, null=True)
    code = models.CharField(max_length=120, blank=True, null=True)
    taux_retenu = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    statut_mode = models.CharField(max_length=40, choices=[("Automatique", "Automatique"), ("Manuel", "Manuel")])
    frais_route = models.CharField(max_length=40, choices=[("Automatique", "Automatique"), ("Manuel", "Manuel")])
    caisse_frais = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse des frais de route
    en_vente = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    resa_max = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    bloquees = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    attribution = models.CharField(max_length=40, choices=[("Manuel", "Manuel"), ("Automatique", "Automatique")])
    personnels = models.ManyToManyField('Allowance', blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("En retard", "En retard"), ("Démarré", "Démarré"), ("Arrivé", "Arrivé"), ("Suspendu", "Suspendu"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En retard", "Suspendu"], target="En attente")
    def wait(self, by, note=""):
        AuditLog.record(self, by, "Mettre en attente", note)

    @transition(field=status, source=["En attente"], target="En retard")
    def late(self, by, note=""):
        AuditLog.record(self, by, "Mettre en retard", note)

    @transition(field=status, source=["En attente", "En retard"], target="Démarré")
    def start(self, by, note=""):
        AuditLog.record(self, by, "Démarrer", note)
        services.tripStart(self)

    @transition(field=status, source=["En attente", "En retard", "Démarré"], target="Suspendu")
    def suspend(self, by, note=""):
        AuditLog.record(self, by, "Suspendre", note)

    @transition(field=status, source=["Démarré"], target="Arrivé")
    def arrive(self, by, note=""):
        AuditLog.record(self, by, "Terminer (arrivé)", note)
        services.tripArrive(self)

    @transition(field=status, source=["En attente", "En retard", "Suspendu"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
        services.tripCancel(self)
```

### API REST

```
GET    /api/bus/voyages/?search=&status=&ordering=&page=
POST   /api/bus/voyages/
GET    /api/bus/voyages/{id}/
PATCH  /api/bus/voyages/{id}/
DELETE /api/bus/voyages/{id}/
POST   /api/bus/voyages/{id}/wait/        # Mettre en attente
POST   /api/bus/voyages/{id}/late/        # Mettre en retard
POST   /api/bus/voyages/{id}/start/        # Démarrer
POST   /api/bus/voyages/{id}/suspend/        # Suspendre
POST   /api/bus/voyages/{id}/arrive/        # Terminer (arrivé)
POST   /api/bus/voyages/{id}/cancel/        # Annuler
POST   /api/bus/voyages/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/voy/voy-voyages` (ou Next.js `app/voy/voy-voyages/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Véhicules, Personnels navigants, Commissions, Frais de route, Planification, Contrôle avant départ, Billets, Bagages, Expédition, Opérations
- Mène vers : Contrôle avant départ, Vente de billets, Billets, Expédition, Opérations
