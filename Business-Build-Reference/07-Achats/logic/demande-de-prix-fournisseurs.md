# Demandes de prix

> Achats · écran `demande-de-prix-fournisseurs` · ancre de l'application : `index.html#achat-demande`

## Objectif

Demandes de prix fournisseurs de l'existant (Nouveau, Rechercher, Archives, Tous les fournisseurs ; Articles, Emballages, Joindre / Utiliser une pièce jointe).

## Composition de l'écran

- Éditeur de document plein écran : en-tête (tiers, dates, document d'origine), lignes d'articles (référence, désignation, quantité, prix, remise ; gamme de prix et promotions appliquées), emballages, remises globales et taxes, livraison et paiement, totaux en direct (brut, remises, net HT, droit d'accise, TVA, précompte, transport, TTC, avance, reste).
- Chaîne documentaire : chaque document peut être transformé en suivant, avec reprise des lignes et lien d'origine.
- Tableau : N° · Fournisseur · Date · Agence · Articles · Marques · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Non traitée / Traitée / Annulée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer, Transformer en devis, Joindre un document, Marquer traitée, Annuler, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Marquer traitée, Invalider.
- Formulaire assistant en 1 étapes (En-tête), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° | `numero` | code |
| Fournisseur | `_t` (calculée) | texte |
| Date | `date` | date |
| Agence | `agence` | texte |
| Articles | `_q` (calculée) | num |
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
| En-tête | Observation | `observation` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Marquer traitée | Non traitée | **Traitée** | — | — |
| Annuler | Non traitée | **Annulée** | Motif : Motif | — |
| Invalider | Traitée, Annulée | **Non traitée** | — | — |

## Règles de gestion

- Aucun montant : liste d'articles et de quantités demandées.
- « Transformer en devis » crée le devis avec les mêmes articles (quantités disponibles et prix à saisir) ; la demande passe « Traitée ».

## Implémentation

- Model `CommercialDocument(direction=PURCHASE, kind=DEMANDE, number, date, partner, branch, source_document, status, discount_type, discount, rebate_rate, cash_discount_rate, vat_rate, withholding_rate, excise_rate, excise_abatement_rate, transport_fee, …)` + `DocumentLine(item|packaging, label, qty, unit_price, discount, total)`.

### Modèle Django (squelette)

```python
class Doc(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    tiers = models.ForeignKey(..., on_delete=models.PROTECT)  # Fournisseur
    numero = models.CharField(max_length=120, blank=True, null=True)
    date = models.DateField()
    source = models.CharField(max_length=120, blank=True, null=True)
    observation = models.TextField(blank=True)
    status = FSMField(default="Non traitée", choices=[("Non traitée", "Non traitée"), ("Traitée", "Traitée"), ("Annulée", "Annulée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Non traitée"], target="Traitée")
    def treat(self, by, note=""):
        AuditLog.record(self, by, "Marquer traitée", note)

    @transition(field=status, source=["Non traitée"], target="Annulée")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)

    @transition(field=status, source=["Traitée", "Annulée"], target="Non traitée")
    def reopen(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/biz/docs/?search=&status=&ordering=&page=
POST   /api/biz/docs/
GET    /api/biz/docs/{id}/
PATCH  /api/biz/docs/{id}/
DELETE /api/biz/docs/{id}/
POST   /api/biz/docs/{id}/treat/        # Marquer traitée
POST   /api/biz/docs/{id}/cancel/        # Annuler
POST   /api/biz/docs/{id}/reopen/        # Invalider
POST   /api/biz/docs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/achat/achat-demande/` (templates) ou Next.js `app/achat/achat-demande/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Fournisseurs
- Mène vers : Devis
