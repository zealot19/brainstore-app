# Transactions

> Saisies comptables · écran `imports-des-modules` · ancre de l'application : `index.html#saisie-transactions`

## Objectif

Transactions de l'existant (Importer, Valider, Invalider, Recherche avancée).

## Composition de l'écran

- Assistant « Importer » : Module (G-Booking, G-HR & Payroll, G-Business), Type d'import selon le module (G-Booking : Réservations, Colisage, Dépenses ; G-HR : Salaires, Paiements ; G-Business : Achats, Ventes, Variations de stock, Règlements clients / fournisseurs, Opérations diverses, Tout), Type d'opération, Partenaire, Journal, Agence, Période (mois / année ou dates) → aperçu des écritures générées → import.
- Tableau : Numéro · Libellé · Agence · Journal · Opérations · Type · Module · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (G-Booking / G-HR & Payroll / G-Business), Recharger, Nouveau, Importer.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Voir les opérations, Valider, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Numéro | `numero` | code |
| Libellé | `libelle` | texte |
| Agence | `agence` | texte |
| Journal | `journal` | code |
| Opérations | `_n` (calculée) | num |
| Type | `type` | texte |
| Module | `module` | chip |
| Montant | `_m` (calculée) | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Type | `type` | text |  |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Description | `description` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Non validée | **Validée** | Toutes les écritures équilibrées de la transaction sont validées. | `validateTransaction` |
| Invalider | Validée | **Non validée** | Motif : Motif | `invalidateTransaction` |

## Règles de gestion

- Un import est idempotent : la même source (module, type, agence, période) ne peut être importée deux fois tant que la transaction existe.
- Les écritures importées sont créées en brouillon (ou validées si le Paramétrage le prévoit).
- Valider la transaction valide ses écritures équilibrées ; Invalider les repasse en brouillon.
- Supprimer une transaction supprime ses écritures en brouillon ; impossible si l'une est validée.

## Implémentation

- Model `ImportBatch(number, module, kind, branch?, journal, period_from, period_to, label, description, status, source_hash)` ; chaque écriture porte `transaction_id` et `source_ref` (n° de session, de bulletin…).
- Les modules exposent un contrat d'export (G-Booking `/api/bus/accounting/export/`, G-HR `/api/hr/accounting/export/`).

### Modèle Django (squelette)

```python
class Transaction(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    type = models.CharField(max_length=120, blank=True, null=True)
    libelle = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    status = FSMField(default="Non validée", choices=[("Non validée", "Non validée"), ("Validée", "Validée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Non validée"], target="Validée")
    def validate(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)
        services.validateTransaction(self)

    @transition(field=status, source=["Validée"], target="Non validée")
    def invalidate(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
        services.invalidateTransaction(self)
```

### API REST

```
GET    /api/acc/transactions/?search=&status=&ordering=&page=
POST   /api/acc/transactions/
GET    /api/acc/transactions/{id}/
PATCH  /api/acc/transactions/{id}/
DELETE /api/acc/transactions/{id}/
POST   /api/acc/transactions/{id}/validate/        # Valider
POST   /api/acc/transactions/{id}/invalidate/        # Invalider
POST   /api/acc/transactions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/saisie/saisie-transactions/` (templates) ou Next.js `app/saisie/saisie-transactions/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord
- Mène vers : Opérations
