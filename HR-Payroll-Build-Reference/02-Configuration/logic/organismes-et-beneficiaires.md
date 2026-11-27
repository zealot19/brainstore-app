# Partenaires

> Configuration · écran `organismes-et-beneficiaires` · ancre de l'application : `index.html#conf-partenaires`

## Objectif

Tiers externes : bénéficiaires des retenues (Retenues sur salaire) et entreprises du personnel extérieur.

## Composition de l'écran

- Tableau : Code · Libellé · Mode de paiement · Domiciliation · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Mode de paiement | `mode` | texte |
| Domiciliation | `domiciliation` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Domiciliation bancaire | `domiciliation` | text |  |  |
| — | N° de compte | `compte` | text |  |  |
| — | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire |
| — | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Adresse | `adresse` | textarea |  |  |

## Règles de gestion

- Banque requise si mode = Virement ou Chèque ; caisse requise si Espèce.

## Implémentation

- Model `Partner(code, label, bank_domiciliation, account_no, payment_mode, treasury FK)`.

### Modèle Django (squelette)

```python
class Partenaire(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    domiciliation = models.CharField(max_length=120, blank=True, null=True)
    compte = models.CharField(max_length=120, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    adresse = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/partenaires/?search=&status=&ordering=&page=
POST   /api/hr/partenaires/
GET    /api/hr/partenaires/{id}/
PATCH  /api/hr/partenaires/{id}/
DELETE /api/hr/partenaires/{id}/
POST   /api/hr/partenaires/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-partenaires` (ou Next.js `app/conf/conf-partenaires/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Trésorerie, Personnel extérieur
- Mène vers : Retenues sur salaire, Personnel extérieur, Paiements
