# Caisses et banques

> Trésorerie · écran `caisses-banques-et-gestionnaires` · ancre de l'application : `index.html#tres-caisses`

## Objectif

Écran Caisses de l'existant (Billetage, Gestionnaires, Corbeille).

## Composition de l'écran

- Tableau : Code · Désignation · Agence · Nature · Solde · Session · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Ouverte / Fermée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Billetage, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `designation` | texte |
| Agence | `agence` | texte |
| Nature | `nature` | chip |
| Solde | `solde` | money, total en pied |
| Session | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Désignation | `designation` | text | Oui |  |
| — | Nature | `nature` | select |  | Principal / Guichet / Agence / Tiers / Dépôt |
| — | Compte comptable | `compte` | text |  |  |
| — | Solde minimal | `soldeMin` | money |  |  |
| — | Gestionnaires (utilisateurs) | `gestionnaires` | chips |  | admin / guichet33 / guichet37 / guichet40 / courrier2 / courrier4 / bagage6 |

## Règles de gestion

- Natures : Principal (caisse centrale), Guichet, Agence, Tiers, Dépôt, Retrait, Dépense, Recette (drapeaux de l'existant).
- Seuls les gestionnaires peuvent ouvrir une session sur la caisse.
- Supprimer = mettre à la corbeille si aucune opération.

## Implémentation

- Model `CashDesk(branch, code, label, flags[], gl_account, min_balance, balance, currency, managers M2M, active)`.

### Modèle Django (squelette)

```python
class Caisse(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120)
    designation = models.CharField(max_length=120)
    nature = models.CharField(max_length=40, choices=[("Principal", "Principal"), ("Guichet", "Guichet"), ("Agence", "Agence"), ("Tiers", "Tiers"), ("Dépôt", "Dépôt")])
    compte = models.CharField(max_length=120, blank=True, null=True)
    solde_min = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    gestionnaires = models.ManyToManyField('Allowance', blank=True)
    status = FSMField(default="Ouverte", choices=[("Ouverte", "Ouverte"), ("Fermée", "Fermée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/caisses/?search=&status=&ordering=&page=
POST   /api/bus/caisses/
GET    /api/bus/caisses/{id}/
PATCH  /api/bus/caisses/{id}/
DELETE /api/bus/caisses/{id}/
POST   /api/bus/caisses/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/tres/tres-caisses` (ou Next.js `app/tres/tres-caisses/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Ma caisse, Banques
