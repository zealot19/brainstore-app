# Règlements clients

> Règlements · écran `encaissements-clients` · ancre de l'application : `index.html#regl-vente`

## Objectif

Règlements clients de l'existant (Type : dépôt compte tiers, règlement facture unique, factures multiples ; mode ; trésorerie ; frais ; statut en portefeuille / remis à l'encaissement / à l'escompte ; effet de commerce ; Factures, Déverrouiller, Invalider).

## Composition de l'écran

- Éditeur : tiers, mode, montant, trésorerie, puis grille des factures ouvertes du tiers (reste dû) avec affectation automatique (la plus ancienne d'abord) ou manuelle ; le surplus reste en dépôt sur le compte du tiers.
- Tableau : Mode · Pièce · Client · Trésorerie · Date · Factures · Agence · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En portefeuille / Remis à l'encaissement / Encaissé / Annulé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer le reçu, Remettre à l'encaissement, Encaisser, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Remettre à l'encaissement, Encaisser.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Mode | `mode` | chip |
| Pièce | `piece` | code |
| Client | `_t` (calculée) | texte |
| Trésorerie | `tresor` | texte |
| Date | `date` | date |
| Factures | `_f` (calculée) | texte |
| Agence | `agence` | texte |
| Montant | `montant` | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Client | `tiers` | select | Oui | Référentiel (liste dynamique) |
| — | Type de règlement | `typeReg` | select |  | Règlement de factures / Dépôt sur compte tiers |
| — | Mode de paiement | `mode` | select |  | Espèces / Chèque / Virement / Versement / Mobile Money / Effet de commerce |
| — | N° reçu / bordereau / effet / virement | `piece` | text |  |  |
| — | Date | `date` | date | Oui |  |
| — | Trésorerie | `tresor` | select |  | Référentiel (liste dynamique) |
| — | Montant | `montant` | money | Oui |  |
| — | Frais | `frais` | money |  |  |
| — | Statut | `statut` | select |  | En portefeuille / Remis à l'encaissement / Encaissé |
| — | Échéance (effet) | `echeance` | date |  |  |
| — | Retenue à la source | `retenue` | money |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Remettre à l'encaissement | En portefeuille | **Remis à l'encaissement** | — | — |
| Encaisser | En portefeuille, Remis à l'encaissement | **Encaissé** | — | — |
| Invalider | En portefeuille, Remis à l'encaissement, Encaissé | **Annulé** | Motif : Motif | `cancelPayment` |

## Règles de gestion

- Σ affectations ≤ montant ; affectation ≤ reste de chaque facture.
- Espèces, Mobile Money, virement : encaissé à la date ; chèque et effet : en portefeuille jusqu'à l'encaissement.
- Invalider : désaffecte les factures et annule le mouvement de trésorerie.
- Retenue à la source (ex. précompte retenu par un client public) : diminue le net encaissé, la facture est soldée du montant brut.

## Implémentation

- Models `Payment(direction, number, partner, mode, reference, date, treasury, amount, fees, fee_vat, status, effect_type, due_date, discount, interest, withholding)` + `PaymentAllocation(payment, document, amount)`.

### Modèle Django (squelette)

```python
class Reglement(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    tiers = models.ForeignKey(..., on_delete=models.PROTECT)  # Client
    type_reg = models.CharField(max_length=40, choices=[("Règlement de factures", "Règlement de factures"), ("Dépôt sur compte tiers", "Dépôt sur compte tiers")])
    mode = models.CharField(max_length=40, choices=[("Espèces", "Espèces"), ("Chèque", "Chèque"), ("Virement", "Virement"), ("Versement", "Versement"), ("Mobile Money", "Mobile Money"), ("Effet de commerce", "Effet de commerce")])
    piece = models.CharField(max_length=120, blank=True, null=True)
    date = models.DateField()
    tresor = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trésorerie
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    frais = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    statut = models.CharField(max_length=40, choices=[("En portefeuille", "En portefeuille"), ("Remis à l'encaissement", "Remis à l'encaissement"), ("Encaissé", "Encaissé")])
    echeance = models.DateField(blank=True, null=True)
    retenue = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    status = FSMField(default="En portefeuille", choices=[("En portefeuille", "En portefeuille"), ("Remis à l'encaissement", "Remis à l'encaissement"), ("Encaissé", "Encaissé"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En portefeuille"], target="Remis à l'encaissement")
    def remit(self, by, note=""):
        AuditLog.record(self, by, "Remettre à l'encaissement", note)

    @transition(field=status, source=["En portefeuille", "Remis à l'encaissement"], target="Encaissé")
    def cash(self, by, note=""):
        AuditLog.record(self, by, "Encaisser", note)

    @transition(field=status, source=["En portefeuille", "Remis à l'encaissement", "Encaissé"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
        services.cancelPayment(self)
```

### API REST

```
GET    /api/biz/reglements/?search=&status=&ordering=&page=
POST   /api/biz/reglements/
GET    /api/biz/reglements/{id}/
PATCH  /api/biz/reglements/{id}/
DELETE /api/biz/reglements/{id}/
POST   /api/biz/reglements/{id}/remit/        # Remettre à l'encaissement
POST   /api/biz/reglements/{id}/cash/        # Encaisser
POST   /api/biz/reglements/{id}/cancel/        # Invalider
POST   /api/biz/reglements/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/regl/regl-vente/` (templates) ou Next.js `app/regl/regl-vente/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Clients, Banques, Caisses, Factures, Factures définitives
- Mène vers : Factures, Banques
