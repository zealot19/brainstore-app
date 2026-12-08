# Banques

> Trésorerie · écran `banques-et-mobile-money` · ancre de l'application : `index.html#tres-banques`

## Objectif

Banques de l'existant (dont Mobile Money ; Dépôt, Vente, Achat, Régularisation ; coordonnées bancaires).

## Composition de l'écran

- Tableau : Code · Désignation · Agence · Type · Solde · Devise · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Relevé, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `nom` | texte |
| Agence | `agence` | texte |
| Type | `type` | chip |
| Solde | `_s` (calculée) | money, total en pied |
| Devise | `devise` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Désignation | `nom` | text | Oui |  |
| — | Type de compte | `type` | select |  | Courant / Épargne / Mobile Money |
| — | Compte comptable | `compte` | text |  |  |
| — | Solde minimal | `soldeMin` | money |  |  |
| — | Dépôts | `depot` | toggle |  |  |
| — | Ventes | `vente` | toggle |  |  |
| — | Achats | `achat` | toggle |  |  |
| — | Opérations diverses | `regul` | toggle |  |  |
| — | Code banque | `codeBanque` | text |  |  |
| — | Code agence | `codeAgence` | text |  |  |
| — | N° de compte | `numero` | text |  |  |
| — | Clé RIB | `cle` | text |  |  |
| — | SWIFT | `swift` | text |  |  |
| — | IBAN | `iban` | text |  |  |
| — | Téléphone | `telephone` | text |  |  |
| — | E-mail | `email` | text |  |  |

## Règles de gestion

- Drapeaux : la trésorerie n'apparaît que dans les écrans autorisés (règlements de ventes, d'achats, opérations diverses, dépôts).
- Solde = solde initial + encaissements − décaissements ± transferts ; une sortie sous le solde minimal est refusée.

## Implémentation

- Model `Treasury(kind=BANK|MOBILE_MONEY, code, label, branch, gl_account, min_balance, flags[], bank_details…)` + managers.

### Modèle Django (squelette)

```python
class Banque(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    type = models.CharField(max_length=40, choices=[("Courant", "Courant"), ("Épargne", "Épargne"), ("Mobile Money", "Mobile Money")])
    compte = models.CharField(max_length=120, blank=True, null=True)
    solde_min = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    depot = models.BooleanField(default=False)
    vente = models.BooleanField(default=False)
    achat = models.BooleanField(default=False)
    regul = models.BooleanField(default=False)
    code_banque = models.CharField(max_length=120, blank=True, null=True)
    code_agence = models.CharField(max_length=120, blank=True, null=True)
    numero = models.CharField(max_length=120, blank=True, null=True)
    cle = models.CharField(max_length=120, blank=True, null=True)
    swift = models.CharField(max_length=120, blank=True, null=True)
    iban = models.CharField(max_length=120, blank=True, null=True)
    telephone = models.CharField(max_length=120, blank=True, null=True)
    email = models.CharField(max_length=120, blank=True, null=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/banques/?search=&status=&ordering=&page=
POST   /api/biz/banques/
GET    /api/biz/banques/{id}/
PATCH  /api/biz/banques/{id}/
DELETE /api/biz/banques/{id}/
POST   /api/biz/banques/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/tres/tres-banques/` (templates) ou Next.js `app/tres/tres-banques/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Transferts, Règlements clients, Règlements fournisseurs
- Mène vers : Règlements clients, Transferts
