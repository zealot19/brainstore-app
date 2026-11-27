# Opérations

> Trésorerie · écran `depenses-recettes-transferts` · ancre de l'application : `index.html#tres-operations`

## Objectif

Les 9 écrans d'opérations de l'existant (Dépenses / Recettes tiers, agence, messagerie, Frais de route, Remboursements, Transferts) réunis en un écran filtré par groupe.

## Composition de l'écran

- Tableau : Pièce · Date · Nature · Groupe · Opération · Trésorerie · Véhicule / voyage · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Véhicule / Agence / Messagerie / Voyage / Remboursement / Transfert), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Joindre une pièce, Valider, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Pièce | `piece` | code |
| Date | `date` | date |
| Nature | `nature` | chip |
| Groupe | `groupe` | texte |
| Opération | `operation` | texte |
| Trésorerie | `tresor` | texte |
| Véhicule / voyage | `vehicule` | texte |
| Montant | `montant` | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Nature | `nature` | seg |  | Dépense / Recette / Transfert |
| — | Groupe | `groupe` | select |  | Véhicule / Agence / Messagerie / Voyage / Remboursement / Transfert |
| — | Type d'opération | `operation` | select |  | Référentiel (liste dynamique) |
| — | Trésorerie (−) | `tresor` | select | Oui | Référentiel (liste dynamique) |
| — | Trésorerie (+) | `contrepartie` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Voyage | `voyage` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | N° pièce | `piece` | text |  | Auto si vide. |
| — | Date | `date` | date | Oui |  |
| — | Montant | `montant` | money | Oui |  |
| — | Libellé | `libelle` | text |  |  |
| — | Détail | `detail` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Brouillon | **Validée** | L'opération est imputée à la trésorerie et transmise à G-Accounting. | `opValidate` |
| Invalider | Validée | **Invalidée** | Motif : Motif de l'invalidation | `opInvalidate` |

## Règles de gestion

- N° pièce : EXP-NNNN (dépense), REC-NNNN (recette), TRF-NNNN (transfert).
- Validée : mouvement de trésorerie (solde de la caisse/banque) ; solde après dépense ≥ solde minimal de la trésorerie, sinon refus.
- Pièce jointe obligatoire si le type d'opération l'exige.
- Invalider : extourne (contre-écriture), jamais de suppression d'une opération validée.
- Transfert : débite Trésorerie (−), crédite Trésorerie (+) ; même devise.
- Dépense tiers (groupe Véhicule) : imputée au partenaire propriétaire du véhicule (diminue son solde).

## Implémentation

- Model `CashOperation(number, kind, group, type FK, treasury, counter_treasury?, vehicle?, trip?, date, amount, vat, label, detail, attachment?, status, cash_session?)`.

### Modèle Django (squelette)

```python
class Operation(TimeStampedModel):
    nature = models.CharField(max_length=40, choices=[("Dépense", "Dépense"), ("Recette", "Recette"), ("Transfert", "Transfert")])
    groupe = models.CharField(max_length=40, choices=[("Véhicule", "Véhicule"), ("Agence", "Agence"), ("Messagerie", "Messagerie"), ("Voyage", "Voyage"), ("Remboursement", "Remboursement"), ("Transfert", "Transfert")])
    operation = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Type d'opération
    tresor = models.ForeignKey(..., on_delete=models.PROTECT)  # Trésorerie (−)
    contrepartie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trésorerie (+)
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    voyage = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Voyage
    piece = models.CharField(max_length=120, blank=True, null=True)
    date = models.DateField()
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    libelle = models.CharField(max_length=120, blank=True, null=True)
    detail = models.TextField(blank=True)
    status = FSMField(default="Brouillon", choices=[("Brouillon", "Brouillon"), ("Validée", "Validée"), ("Invalidée", "Invalidée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Brouillon"], target="Validée")
    def validate(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)
        services.opValidate(self)

    @transition(field=status, source=["Validée"], target="Invalidée")
    def invalidate(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
        services.opInvalidate(self)
```

### API REST

```
GET    /api/bus/operations/?search=&status=&ordering=&page=
POST   /api/bus/operations/
GET    /api/bus/operations/{id}/
PATCH  /api/bus/operations/{id}/
DELETE /api/bus/operations/{id}/
POST   /api/bus/operations/{id}/validate/        # Valider
POST   /api/bus/operations/{id}/invalidate/        # Invalider
POST   /api/bus/operations/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/tres/tres-operations` (ou Next.js `app/tres/tres-operations/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Pannes, Frais de route, Types d'opération, Voyages, Billets, Banques
- Mène vers : Types d'opération, Ma caisse, Voyages
