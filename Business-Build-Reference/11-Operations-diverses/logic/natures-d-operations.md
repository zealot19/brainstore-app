# Configuration des opérations

> Opérations diverses · écran `natures-d-operations` · ancre de l'application : `index.html#od-configuration`

## Objectif

Configuration des opérations de l'existant (Type, Groupe, Libellé, Compte, Montant) ; les groupes BUSOPE* sont partagés avec G-Booking.

## Composition de l'écran

- Tableau : Type · Groupe · Libellé · Compte · Montant par défaut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Dépense / Recette), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Groupe | `groupe` | code |
| Libellé | `libelle` | texte |
| Compte | `compte` | code |
| Montant par défaut | `montant` | money |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type | `type` | seg |  | Dépense / Recette |
| — | Groupe | `groupe` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Compte comptable | `compte` | text |  |  |
| — | Montant par défaut | `montant` | money |  |  |

## Règles de gestion

- (Groupe, libellé) unique.
- Le compte sert à l'export vers G-Accounting.

## Implémentation

- Model `OperationNature(kind, group, label, gl_account, default_amount)`.

### Modèle Django (squelette)

```python
class Opconfig(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Dépense", "Dépense"), ("Recette", "Recette")])
    groupe = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    compte = models.CharField(max_length=120, blank=True, null=True)
    montant = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/opconfig/?search=&status=&ordering=&page=
POST   /api/biz/opconfig/
GET    /api/biz/opconfig/{id}/
PATCH  /api/biz/opconfig/{id}/
DELETE /api/biz/opconfig/{id}/
POST   /api/biz/opconfig/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/od/od-configuration/` (templates) ou Next.js `app/od/od-configuration/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Dépenses, Recettes, Opérations clients, Opérations fournisseurs
- Mène vers : Dépenses, Recettes
