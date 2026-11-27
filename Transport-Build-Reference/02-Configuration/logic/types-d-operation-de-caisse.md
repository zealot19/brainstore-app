# Types d'opération

> Configuration · écran `types-d-operation-de-caisse` · ancre de l'application : `index.html#conf-types-operation`

## Objectif

Catalogue des opérations de trésorerie (dépenses tiers / agence / messagerie, frais de route, remboursements, recettes).

## Composition de l'écran

- Tableau : Type · Groupe · Code · Libellé · Compte · Montant par défaut · Pièce requise · Actif · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Voyage / Agence / Véhicule / Messagerie / Remboursement), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Groupe | `groupe` | texte |
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Compte | `compte` | code |
| Montant par défaut | `montant` | money |
| Pièce requise | `requis` | bool |
| Actif | `actif` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type | `type` | seg |  | Dépense / Recette |
| — | Groupe | `groupe` | select |  | Voyage / Agence / Véhicule / Messagerie / Remboursement |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Compte comptable | `compte` | text |  |  |
| — | Montant par défaut | `montant` | money |  |  |
| — | Pièce justificative requise | `requis` | toggle |  |  |
| — | Actif | `actif` | toggle |  |  |

## Règles de gestion

- (groupe, code) unique.
- Pièce requise ⇒ la validation de l'opération exige une pièce jointe.

## Implémentation

- Model `CashOperationType(kind, group, code, label, gl_account, default_amount, receipt_required, active)`.

### Modèle Django (squelette)

```python
class Typeop(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Dépense", "Dépense"), ("Recette", "Recette")])
    groupe = models.CharField(max_length=40, choices=[("Voyage", "Voyage"), ("Agence", "Agence"), ("Véhicule", "Véhicule"), ("Messagerie", "Messagerie"), ("Remboursement", "Remboursement")])
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    compte = models.CharField(max_length=120, blank=True, null=True)
    montant = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    requis = models.BooleanField(default=False)
    actif = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/typeops/?search=&status=&ordering=&page=
POST   /api/bus/typeops/
GET    /api/bus/typeops/{id}/
PATCH  /api/bus/typeops/{id}/
DELETE /api/bus/typeops/{id}/
POST   /api/bus/typeops/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-types-operation` (ou Next.js `app/conf/conf-types-operation/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Opérations
- Mène vers : Opérations
