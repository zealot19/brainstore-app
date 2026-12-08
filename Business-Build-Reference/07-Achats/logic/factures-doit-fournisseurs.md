# Factures

> Achats · écran `factures-doit-fournisseurs` · ancre de l'application : `index.html#achat-facture`

## Objectif

Factures fournisseurs de l'existant (Nouveau, Rechercher, Archives, Tous les fournisseurs ; Articles, Emballages, Joindre / Utiliser une pièce jointe).

## Composition de l'écran

- Éditeur de document plein écran : en-tête (tiers, dates, document d'origine), lignes d'articles (référence, désignation, quantité, prix, remise ; gamme de prix et promotions appliquées), emballages, remises globales et taxes, livraison et paiement, totaux en direct (brut, remises, net HT, droit d'accise, TVA, précompte, transport, TTC, avance, reste).
- Chaîne documentaire : chaque document peut être transformé en suivant, avec reprise des lignes et lien d'origine.
- Tableau : N° · Origine · Fournisseur · Date · Échéance · Agence · Montant TTC · Reste · Marques · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Non réglée / Partiellement réglée / Réglée / Annulée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer, Créer l'avoir, Enregistrer un règlement, Verrouiller / déverrouiller, Joindre un document, Annuler la facture, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire assistant en 4 étapes (En-tête → Remises et taxes → Livraison → Paiement), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° | `numero` | code |
| Origine | `source` | texte |
| Fournisseur | `_t` (calculée) | texte |
| Date | `date` | date |
| Échéance | `_ech` (calculée) | date |
| Agence | `agence` | texte |
| Montant TTC | `_m` (calculée) | money, total en pied |
| Reste | `_r` (calculée) | money, total en pied |
| Marques | `_pj` (calculée) | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| En-tête | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| En-tête | Fournisseur | `tiers` | select | Oui | Référentiel (liste dynamique) |
| En-tête | Numéro | `numero` | text |  |  |
| En-tête | Date | `date` | date | Oui |  |
| En-tête | Document d'origine | `source` | text |  |  |
| Remises et taxes | Type de remise | `remType` | seg |  | Pourcentage / Constant |
| Remises et taxes | Remise | `remise` | number |  |  |
| Remises et taxes | Rabais (%) | `rabais` | number |  |  |
| Remises et taxes | Escompte (%) | `escompte` | number |  |  |
| Remises et taxes | TVA | `tva` | select |  | 0 % / 19,25 % |
| Remises et taxes | Précompte | `precompte` | select |  | 0 % / 1 % / 5 % |
| Remises et taxes | Droit d'accise | `da` | select |  | 0 % / 25 % |
| Remises et taxes | Abattement | `abattement` | select |  | 10 % / 15 % |
| Remises et taxes | Frais de transport | `transport` | money |  |  |
| Livraison | Mode de livraison | `modeLivraison` | text |  |  |
| Livraison | Destinataire | `nomLivraison` | text |  |  |
| Livraison | Adresse de livraison | `adresseLivraison` | text |  |  |
| Livraison | Téléphone | `telLivraison` | text |  |  |
| Livraison | Emballages | `emballage` | select |  | Aucun / Emballages consignés / Emballages vendus |
| Livraison | Délai de consignation | `delaiConsigne` | number (jours) |  |  |
| Paiement | Mode de paiement | `modePaiement` | select |  | Espèces / Chèque / Virement / Versement / Mobile Money / Effet de commerce |
| Paiement | Trésorerie | `tresor` | select |  | Référentiel (liste dynamique) |
| Paiement | Délai de paiement | `delaiPaiement` | number (jours) |  |  |
| Paiement | Avance | `avance` | money |  |  |
| En-tête | Observation | `observation` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Annuler la facture | Non réglée | **Annulée** | Motif : Motif (un avoir est préférable pour une facture transmise) | `cancelInvoice` |

## Règles de gestion

- Montants : brut HT − remise − rabais − escompte = net HT ; droit d'accise = net HT × (1 − abattement) × taux ; TVA = (net HT + droit d'accise) × 19,25 % ; précompte = net HT × taux ; transport ; net à payer TTC.
- Sans livraison préalable : facture directe, le stock bouge à la création.
- Statut calculé par les règlements : Non réglée → Partiellement réglée → Réglée ; échéance = date + délai de paiement.
- Verrouiller : plus aucune modification (facture transmise) ; correction par avoir.
- Annuler : seulement sans règlement ; sinon avoir.

## Implémentation

- Model `CommercialDocument(direction=PURCHASE, kind=FACTURE, number, date, partner, branch, source_document, status, discount_type, discount, rebate_rate, cash_discount_rate, vat_rate, withholding_rate, excise_rate, excise_abatement_rate, transport_fee, …)` + `DocumentLine(item|packaging, label, qty, unit_price, discount, total)`.

### Modèle Django (squelette)

```python
class Doc(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    tiers = models.ForeignKey(..., on_delete=models.PROTECT)  # Fournisseur
    numero = models.CharField(max_length=120, blank=True, null=True)
    date = models.DateField()
    source = models.CharField(max_length=120, blank=True, null=True)
    rem_type = models.CharField(max_length=40, choices=[("Pourcentage", "Pourcentage"), ("Constant", "Constant")])
    remise = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    rabais = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    escompte = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    tva = models.CharField(max_length=40, choices=[("0", "0 %"), ("19.25", "19,25 %")])
    precompte = models.CharField(max_length=40, choices=[("0", "0 %"), ("1", "1 %"), ("5", "5 %")])
    da = models.CharField(max_length=40, choices=[("0", "0 %"), ("25", "25 %")])
    abattement = models.CharField(max_length=40, choices=[("10", "10 %"), ("15", "15 %")])
    transport = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mode_livraison = models.CharField(max_length=120, blank=True, null=True)
    nom_livraison = models.CharField(max_length=120, blank=True, null=True)
    adresse_livraison = models.CharField(max_length=120, blank=True, null=True)
    tel_livraison = models.CharField(max_length=120, blank=True, null=True)
    emballage = models.CharField(max_length=40, choices=[("Aucun", "Aucun"), ("Emballages consignés", "Emballages consignés"), ("Emballages vendus", "Emballages vendus")])
    delai_consigne = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    mode_paiement = models.CharField(max_length=40, choices=[("Espèces", "Espèces"), ("Chèque", "Chèque"), ("Virement", "Virement"), ("Versement", "Versement"), ("Mobile Money", "Mobile Money"), ("Effet de commerce", "Effet de commerce")])
    tresor = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trésorerie
    delai_paiement = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    avance = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    observation = models.TextField(blank=True)
    status = FSMField(default="Non réglée", choices=[("Non réglée", "Non réglée"), ("Partiellement réglée", "Partiellement réglée"), ("Réglée", "Réglée"), ("Annulée", "Annulée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Non réglée"], target="Annulée")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler la facture", note)
        services.cancelInvoice(self)
```

### API REST

```
GET    /api/biz/docs/?search=&status=&ordering=&page=
POST   /api/biz/docs/
GET    /api/biz/docs/{id}/
PATCH  /api/biz/docs/{id}/
DELETE /api/biz/docs/{id}/
POST   /api/biz/docs/{id}/cancel/        # Annuler la facture
POST   /api/biz/docs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/achat/achat-facture/` (templates) ou Next.js `app/achat/achat-facture/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Fournisseurs, Devis, Commandes, Livraisons, Règlements fournisseurs
- Mène vers : Avoirs, Règlements fournisseurs
