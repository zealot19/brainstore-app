# Bagages

> Bagages · écran `bagages-en-soute` · ancre de l'application : `index.html#bag-bagages`

## Objectif

Modes Création, Édition et Afficher tout des bagages.

## Composition de l'écran

- Tableau : N° ticket · Voyageur · Type · Description · Voyage · Nb · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Enregistré / Chargé / Arrivé / Retiré / Annulé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer l'étiquette, Charger, Marquer arrivé, Remettre au voyageur, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Charger, Marquer arrivé, Annuler, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° ticket | `ticket` | code |
| Voyageur | `expediteur` | texte |
| Type | `typeBagage` | code |
| Description | `description` | texte |
| Voyage | `voyage` | code |
| Nb | `nombre` | num |
| Montant | `montant` | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Voyage | `voyage` | select | Oui | Référentiel (liste dynamique) |
| — | Billet du passager | `ticketPassager` | select |  | Référentiel (liste dynamique) |
| — | Nom du voyageur / expéditeur | `expediteur` | text | Oui |  |
| — | Téléphone | `telephone` | text | Oui |  |
| — | Type de bagage | `typeBagage` | select |  | Référentiel (liste dynamique) |
| — | Nombre | `nombre` | number |  |  |
| — | Valeur déclarée | `valeur` | money |  |  |
| — | Tarif | `montant` | money |  |  |
| — | Description | `description` | text |  |  |
| — | Mode de paiement | `mode` | select |  | Espèces / Mobile Money / Virement / Gratuit |
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Charger | Enregistré | **Chargé** | — | — |
| Marquer arrivé | Chargé | **Arrivé** | — | — |
| Remettre au voyageur | Arrivé | **Retiré** | Motif : N° de pièce de la personne qui retire | `withdrawBag` |
| Annuler | Enregistré | **Annulé** | Le montant est remboursé (Trésorerie › Remboursements). | `refundBag` |

## Règles de gestion

- Franchise : 1 bagage ≤ franchise kg gratuit avec un billet (type BAGS) ; au-delà type BAGX.
- Prix ∈ [min, max] du type.
- Chargé automatiquement au démarrage du voyage ; Arrivé à l'arrivée du voyage.
- Retrait : contrôle du ticket et de la pièce ; date de retrait enregistrée.

## Implémentation

- Model `Baggage(number, trip, ticket?, owner_name, phone, id_no, type, count, declared_value, price, description, payment_mode, cash_session, status, withdrawn_at, withdrawn_by_id_no)`.

### Modèle Django (squelette)

```python
class Bagage(TimeStampedModel):
    voyage = models.ForeignKey(..., on_delete=models.PROTECT)  # Voyage
    ticket_passager = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Billet du passager
    expediteur = models.CharField(max_length=120)
    telephone = models.CharField(max_length=120)
    type_bagage = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Type de bagage
    nombre = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    valeur = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    montant = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    description = models.CharField(max_length=120, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Espèces", "Espèces"), ("Mobile Money", "Mobile Money"), ("Virement", "Virement"), ("Gratuit", "Gratuit")])
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    status = FSMField(default="Enregistré", choices=[("Enregistré", "Enregistré"), ("Chargé", "Chargé"), ("Arrivé", "Arrivé"), ("Retiré", "Retiré"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Enregistré"], target="Chargé")
    def load(self, by, note=""):
        AuditLog.record(self, by, "Charger", note)

    @transition(field=status, source=["Chargé"], target="Arrivé")
    def arrive(self, by, note=""):
        AuditLog.record(self, by, "Marquer arrivé", note)

    @transition(field=status, source=["Arrivé"], target="Retiré")
    def withdraw(self, by, note=""):
        AuditLog.record(self, by, "Remettre au voyageur", note)
        services.withdrawBag(self)

    @transition(field=status, source=["Enregistré"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
        services.refundBag(self)
```

### API REST

```
GET    /api/bus/bagages/?search=&status=&ordering=&page=
POST   /api/bus/bagages/
GET    /api/bus/bagages/{id}/
PATCH  /api/bus/bagages/{id}/
DELETE /api/bus/bagages/{id}/
POST   /api/bus/bagages/{id}/load/        # Charger
POST   /api/bus/bagages/{id}/arrive/        # Marquer arrivé
POST   /api/bus/bagages/{id}/withdraw/        # Remettre au voyageur
POST   /api/bus/bagages/{id}/cancel/        # Annuler
POST   /api/bus/bagages/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/bag/bag-bagages` (ou Next.js `app/bag/bag-bagages/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Types de colis et bagages, Retrait des bagages
- Mène vers : Retrait des bagages, Voyages
