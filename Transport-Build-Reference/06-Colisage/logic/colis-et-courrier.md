# Colis

> Colisage · écran `colis-et-courrier` · ancre de l'application : `index.html#col-colis`

## Objectif

Mode Création, Édition et Afficher tout du colisage ; le suivi complet passe par Expédition → Réception → Livraison.

## Composition de l'écran

- Tableau : N° colis · Expéditeur · Destinataire · Type · Destination · Voyage · Saisi le · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Enregistré / Expédié / Reçu / Livré / Annulé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer le reçu, Suivi du colis, Annuler, Déclarer perdu, Déclarer endommagé, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Annuler, Supprimer.
- Formulaire assistant en 4 étapes (Envoi → Expéditeur → Destinataire → Colis et paiement), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° colis | `ticket` | code |
| Expéditeur | `expediteur` | texte |
| Destinataire | `destinataire` | texte |
| Type | `type` | code |
| Destination | `destination` | texte |
| Voyage | `voyage` | texte |
| Saisi le | `saisie` | date |
| Montant | `montant` | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Envoi | Trajet | `trajet` | select |  | Référentiel (liste dynamique) |
| Envoi | Destination | `destination` | select |  | Référentiel (liste dynamique) |
| Envoi | Type de colis | `type` | select |  | Référentiel (liste dynamique) |
| Envoi | Nature | `nature` | select |  | Référentiel (liste dynamique) |
| Expéditeur | Téléphone de l'expéditeur | `telExpediteur` | text | Oui |  |
| Expéditeur | Nom de l'expéditeur | `expediteur` | text | Oui |  |
| Expéditeur | N° pièce | `pieceExpediteur` | text |  |  |
| Destinataire | Téléphone du destinataire | `telDestinataire` | text | Oui |  |
| Destinataire | Nom du destinataire | `destinataire` | text | Oui |  |
| Destinataire | N° CNI du destinataire | `cniDestinataire` | text |  |  |
| Colis et paiement | Nombre de colis | `nombre` | number |  |  |
| Colis et paiement | Valeur déclarée | `valeur` | money |  |  |
| Colis et paiement | Poids | `poids` | number |  |  |
| Colis et paiement | Unité | `unite` | select |  | kg / g |
| Colis et paiement | Description | `description` | text | Oui |  |
| Colis et paiement | Contenu | `contenu` | text |  |  |
| Colis et paiement | Tarif | `montant` | money | Oui |  |
| Colis et paiement | Mode de paiement | `mode` | select |  | Espèces / Mobile Money / Virement / Gratuit / Payé à l'arrivée |
| Colis et paiement | Caisse | `caisse` | select |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Annuler | Enregistré | **Annulé** | Le montant est remboursé à l'expéditeur. | `refundParcel` |
| Déclarer perdu | Expédié, Reçu | **Perdu** | Motif : Constat | — |
| Déclarer endommagé | Reçu | **Endommagé** | Motif : Constat | — |

## Règles de gestion

- Prix ∈ [min, max] du type ; « Payé à l'arrivée » : encaissé par la caisse de destination à la livraison.
- SMS automatique à l'expéditeur (enregistré) et au destinataire (reçu) si activés.
- Annulation possible tant que non expédié.
- Changer le type : recalcul du prix et écart encaissé/remboursé.

## Implémentation

- Model `Parcel(number, route, to_station, type, nature, sender_name, sender_phone, sender_id_no, recipient_name, recipient_phone, recipient_id_no, count, declared_value, weight, unit, description, content, price, payment_mode, cash_session, trip?, status, lost_count, damaged_count, received_at, delivered_at)`.

### Modèle Django (squelette)

```python
class Coli(TimeStampedModel):
    trajet = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trajet
    destination = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Destination
    type = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Type de colis
    nature = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Nature
    tel_expediteur = models.CharField(max_length=120)
    expediteur = models.CharField(max_length=120)
    piece_expediteur = models.CharField(max_length=120, blank=True, null=True)
    tel_destinataire = models.CharField(max_length=120)
    destinataire = models.CharField(max_length=120)
    cni_destinataire = models.CharField(max_length=120, blank=True, null=True)
    nombre = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    valeur = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    poids = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    unite = models.CharField(max_length=40, choices=[("kg", "kg"), ("g", "g")])
    description = models.CharField(max_length=120)
    contenu = models.CharField(max_length=120, blank=True, null=True)
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    mode = models.CharField(max_length=40, choices=[("Espèces", "Espèces"), ("Mobile Money", "Mobile Money"), ("Virement", "Virement"), ("Gratuit", "Gratuit"), ("Payé à l'arrivée", "Payé à l'arrivée")])
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    status = FSMField(default="Enregistré", choices=[("Enregistré", "Enregistré"), ("Expédié", "Expédié"), ("Reçu", "Reçu"), ("Livré", "Livré"), ("Annulé", "Annulé"), ("Perdu", "Perdu"), ("Endommagé", "Endommagé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Enregistré"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
        services.refundParcel(self)

    @transition(field=status, source=["Expédié", "Reçu"], target="Perdu")
    def lost(self, by, note=""):
        AuditLog.record(self, by, "Déclarer perdu", note)

    @transition(field=status, source=["Reçu"], target="Endommagé")
    def damaged(self, by, note=""):
        AuditLog.record(self, by, "Déclarer endommagé", note)
```

### API REST

```
GET    /api/bus/colis/?search=&status=&ordering=&page=
POST   /api/bus/colis/
GET    /api/bus/colis/{id}/
PATCH  /api/bus/colis/{id}/
DELETE /api/bus/colis/{id}/
POST   /api/bus/colis/{id}/cancel/        # Annuler
POST   /api/bus/colis/{id}/lost/        # Déclarer perdu
POST   /api/bus/colis/{id}/damaged/        # Déclarer endommagé
POST   /api/bus/colis/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/col/col-colis` (ou Next.js `app/col/col-colis/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Natures des colis, Types de colis et bagages, Expédition, Réception, Livraison
- Mène vers : Expédition, Réception, Livraison
