# Devis

> Achats · écran `devis-proforma-fournisseurs` · ancre de l'application : `index.html#achat-devis`

## Objectif

Devis fournisseurs de l'existant (Nouveau, Rechercher, Archives, Tous les fournisseurs ; Articles, Emballages, Joindre / Utiliser une pièce jointe).

## Composition de l'écran

- Éditeur de document plein écran : en-tête (tiers, dates, document d'origine), lignes d'articles (référence, désignation, quantité, prix, remise ; gamme de prix et promotions appliquées), emballages, remises globales et taxes, livraison et paiement, totaux en direct (brut, remises, net HT, droit d'accise, TVA, précompte, transport, TTC, avance, reste).
- Chaîne documentaire : chaque document peut être transformé en suivant, avec reprise des lignes et lien d'origine.
- Tableau : N° · Origine · Fournisseur · Date · Agence · Montant TTC · Marques · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Non validé / Validé / Annulé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer, Transformer en commande, Créer la facture, Joindre un document, Valider, Invalider, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Invalider.
- Formulaire assistant en 3 étapes (En-tête → Remises et taxes → Livraison), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° | `numero` | code |
| Origine | `source` | texte |
| Fournisseur | `_t` (calculée) | texte |
| Date | `date` | date |
| Agence | `agence` | texte |
| Montant TTC | `_m` (calculée) | money, total en pied |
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
| En-tête | Validité | `validite` | number (jours) |  |  |
| Livraison | Mode de livraison | `modeLivraison` | text |  |  |
| Livraison | Destinataire | `nomLivraison` | text |  |  |
| Livraison | Adresse de livraison | `adresseLivraison` | text |  |  |
| Livraison | Téléphone | `telLivraison` | text |  |  |
| Livraison | Emballages | `emballage` | select |  | Aucun / Emballages consignés / Emballages vendus |
| Livraison | Délai de consignation | `delaiConsigne` | number (jours) |  |  |
| En-tête | Observation | `observation` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Non validé | **Validé** | — | — |
| Invalider | Validé | **Non validé** | — | — |
| Annuler | Non validé, Validé | **Annulé** | Motif : Motif | — |

## Règles de gestion

- Validité en jours ; un devis expiré ne peut plus être transformé (il peut être dupliqué).
- « Transformer en commande » ou « en facture » reprend articles, remises, taxes et conditions.

## Implémentation

- Model `CommercialDocument(direction=PURCHASE, kind=DEVIS, number, date, partner, branch, source_document, status, discount_type, discount, rebate_rate, cash_discount_rate, vat_rate, withholding_rate, excise_rate, excise_abatement_rate, transport_fee, …)` + `DocumentLine(item|packaging, label, qty, unit_price, discount, total)`.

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
    validite = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    mode_livraison = models.CharField(max_length=120, blank=True, null=True)
    nom_livraison = models.CharField(max_length=120, blank=True, null=True)
    adresse_livraison = models.CharField(max_length=120, blank=True, null=True)
    tel_livraison = models.CharField(max_length=120, blank=True, null=True)
    emballage = models.CharField(max_length=40, choices=[("Aucun", "Aucun"), ("Emballages consignés", "Emballages consignés"), ("Emballages vendus", "Emballages vendus")])
    delai_consigne = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    observation = models.TextField(blank=True)
    status = FSMField(default="Non validé", choices=[("Non validé", "Non validé"), ("Validé", "Validé"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Non validé"], target="Validé")
    def validate(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["Validé"], target="Non validé")
    def invalidate(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)

    @transition(field=status, source=["Non validé", "Validé"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
```

### API REST

```
GET    /api/biz/docs/?search=&status=&ordering=&page=
POST   /api/biz/docs/
GET    /api/biz/docs/{id}/
PATCH  /api/biz/docs/{id}/
DELETE /api/biz/docs/{id}/
POST   /api/biz/docs/{id}/validate/        # Valider
POST   /api/biz/docs/{id}/invalidate/        # Invalider
POST   /api/biz/docs/{id}/cancel/        # Annuler
POST   /api/biz/docs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/achat/achat-devis/` (templates) ou Next.js `app/achat/achat-devis/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage, Demandes de prix
- Mène vers : Commandes, Factures
