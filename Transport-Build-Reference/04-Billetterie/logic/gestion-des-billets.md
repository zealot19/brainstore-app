# Billets

> Billetterie · écran `gestion-des-billets` · ancre de l'application : `index.html#bil-billets`

## Objectif

Modes Édition, Retour et Afficher tout de l'existant.

## Composition de l'écran

- Filtres : statut, recherche (n°, nom, téléphone), période (date de création / départ).
- Actions de masse : Annuler, Mettre en retard, Imprimer en lot.
- Tableau : N° billet · Voyageur · Trajet · Destination · Cat. · Départ · Siège · Caisse · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Réservé / Payé / Embarqué / Non-partant / Annulé / Remboursé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Réimprimer le billet, Changer de voyage, Encaisser le solde, Embarquer, Déclarer non-partant, Annuler le billet, Rembourser, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Encaisser le solde, Embarquer, Déclarer non-partant, Rembourser, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° billet | `ticket` | code |
| Voyageur | `client` | texte |
| Trajet | `trajet` | code |
| Destination | `destination` | texte |
| Cat. | `categorie` | chip |
| Départ | `depart` | datetime |
| Siège | `siege` | num |
| Caisse | `caisse` | texte |
| Montant | `montant` | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Nom du voyageur | `client` | text | Oui |  |
| — | Téléphone | `telephone` | text |  |  |
| — | Type de pièce | `typePiece` | select |  | CNI / Passeport / Carte de séjour / Récépissé CNI / Carte d'élève / Enfant / Certificat de perte / Aucune pièce |
| — | N° pièce | `piece` | text |  |  |
| — | Siège | `siege` | number |  |  |
| — | Observation | `observation` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Encaisser le solde | Réservé | **Payé** | — | `payBalance` |
| Embarquer | Payé | **Embarqué** | — | — |
| Déclarer non-partant | Payé, Réservé | **Non-partant** | — | — |
| Annuler le billet | Réservé, Payé, Non-partant | **Annulé** | Motif : Demande du voyageur / Voyage annulé / Erreur de saisie / Double vente | `cancelTicket` |
| Rembourser | Annulé | **Remboursé** | Un remboursement est décaissé sur votre caisse (Trésorerie › Remboursements). | `refundTicket` |

## Règles de gestion

- Changer de voyage : même trajet et catégorie, siège libre, différence de prix encaissée ou remboursée ; interdit après départ.
- Annulation : pénalité paramétrable selon le délai avant départ (proposition : 0 % > 24 h, 10 % < 24 h, 100 % après départ).
- Remboursement : sur la caisse de l'utilisateur, opération « Remboursement réservation » ; billet « Remboursé ».
- Aller-retour : le billet retour est activé à la présentation (mode Retour), siège attribué sur un voyage retour.

## Implémentation

- Model `Ticket(number, trip, client, passenger_name, phone, id_type, id_no, seat, from_station, to_station, fare_class, trip_type, fare, transit_fee, advance, amount_paid, refunded, cash_session, payment_mode, status, late, return_of FK null)`.

### Modèle Django (squelette)

```python
class Reservation(TimeStampedModel):
    client = models.CharField(max_length=120)
    telephone = models.CharField(max_length=120, blank=True, null=True)
    type_piece = models.CharField(max_length=40, choices=[("CNI", "CNI"), ("Passeport", "Passeport"), ("Carte de séjour", "Carte de séjour"), ("Récépissé CNI", "Récépissé CNI"), ("Carte d'élève", "Carte d'élève"), ("Enfant", "Enfant"), ("Certificat de perte", "Certificat de perte"), ("Aucune pièce", "Aucune pièce")])
    piece = models.CharField(max_length=120, blank=True, null=True)
    siege = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    observation = models.TextField(blank=True)
    status = FSMField(default="Réservé", choices=[("Réservé", "Réservé"), ("Payé", "Payé"), ("Embarqué", "Embarqué"), ("Non-partant", "Non-partant"), ("Annulé", "Annulé"), ("Remboursé", "Remboursé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Réservé"], target="Payé")
    def pay(self, by, note=""):
        AuditLog.record(self, by, "Encaisser le solde", note)
        services.payBalance(self)

    @transition(field=status, source=["Payé"], target="Embarqué")
    def board(self, by, note=""):
        AuditLog.record(self, by, "Embarquer", note)

    @transition(field=status, source=["Payé", "Réservé"], target="Non-partant")
    def late(self, by, note=""):
        AuditLog.record(self, by, "Déclarer non-partant", note)

    @transition(field=status, source=["Réservé", "Payé", "Non-partant"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler le billet", note)
        services.cancelTicket(self)

    @transition(field=status, source=["Annulé"], target="Remboursé")
    def refund(self, by, note=""):
        AuditLog.record(self, by, "Rembourser", note)
        services.refundTicket(self)
```

### API REST

```
GET    /api/bus/reservations/?search=&status=&ordering=&page=
POST   /api/bus/reservations/
GET    /api/bus/reservations/{id}/
PATCH  /api/bus/reservations/{id}/
DELETE /api/bus/reservations/{id}/
POST   /api/bus/reservations/{id}/pay/        # Encaisser le solde
POST   /api/bus/reservations/{id}/board/        # Embarquer
POST   /api/bus/reservations/{id}/late/        # Déclarer non-partant
POST   /api/bus/reservations/{id}/cancel/        # Annuler le billet
POST   /api/bus/reservations/{id}/refund/        # Rembourser
POST   /api/bus/reservations/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/bil/bil-billets` (ou Next.js `app/bil/bil-billets/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Voyages, Vente de billets
- Mène vers : Vente de billets, Opérations, Voyages
