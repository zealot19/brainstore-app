# Partenaires

> Configuration · écran `proprietaires-de-vehicules` · ancre de l'application : `index.html#conf-partenaires`

## Objectif

Tiers propriétaires de véhicules : la recette de leurs voyages leur est reversée après commission et frais.

## Composition de l'écran

- Tableau : Code · Nom · Type · Taux retenu · Solde · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Relevé du partenaire, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Nom | `libelle` | texte |
| Type | `type` | chip |
| Taux retenu | `tauxRetenu` | texte |
| Solde | `solde` | money |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Type de partenaire | `type` | seg |  | Physique / Morale |
| — | Compte comptable | `compte` | text |  |  |
| — | Taux retenu | `tauxRetenu` | number (%) |  | Part conservée par la compagnie sur la recette. |
| — | Solde | `solde` | money |  |  |
| — | Boîte postale | `bp` | text |  |  |
| — | Téléphone | `telephone` | text |  |  |
| — | E-mail | `email` | email |  |  |
| — | N° contribuable | `niu` | text |  |  |
| — | Registre de commerce | `rccm` | text |  |  |
| — | Adresse | `adresse` | textarea |  |  |

## Règles de gestion

- Solde = Σ recettes nettes reversables − Σ reversements (Trésorerie › Transferts / Dépenses tiers).
- Taux retenu par défaut appliqué si aucune règle de commission plus précise.

## Implémentation

- Model `Partner(branch, code, label, kind, gl_account, retention_rate, balance, …)`.

### Modèle Django (squelette)

```python
class Partenaire(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    type = models.CharField(max_length=40, choices=[("Physique", "Physique"), ("Morale", "Morale")])
    compte = models.CharField(max_length=120, blank=True, null=True)
    taux_retenu = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    solde = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    bp = models.CharField(max_length=120, blank=True, null=True)
    telephone = models.CharField(max_length=120, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    niu = models.CharField(max_length=120, blank=True, null=True)
    rccm = models.CharField(max_length=120, blank=True, null=True)
    adresse = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/partenaires/?search=&status=&ordering=&page=
POST   /api/bus/partenaires/
GET    /api/bus/partenaires/{id}/
PATCH  /api/bus/partenaires/{id}/
DELETE /api/bus/partenaires/{id}/
POST   /api/bus/partenaires/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-partenaires` (ou Next.js `app/conf/conf-partenaires/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Commissions
- Mène vers : Véhicules, Commissions
