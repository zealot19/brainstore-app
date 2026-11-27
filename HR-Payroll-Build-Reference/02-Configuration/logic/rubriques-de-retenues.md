# Retenues sur salaire

> Configuration · écran `rubriques-de-retenues` · ancre de l'application : `index.html#conf-retenues`

## Objectif

Catalogue des retenues. Une retenue = (assiette × taux) ou barème(assiette) ou réglementation.

## Composition de l'écran

- Tableau : Code · Libellé · Type · Assiette · Barème · Salarial · Patronal · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Impôt / Taxe / Cotisation sociale / Prêts / avances), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Type | `type` | texte |
| Assiette | `base` | code |
| Barème | `bareme` | texte |
| Salarial | `tauxSal` | texte |
| Patronal | `tauxPat` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type de retenue | `type` | select |  | Impôt / Taxe / Cotisation sociale / Prêts / avances |
| — | Attribution | `attribution` | seg |  | Manuel / Automatique |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Bénéficiaire | `beneficiaire` | select |  | Référentiel (liste dynamique) |
| — | Base de calcul | `base` | select |  | Référentiel (liste dynamique) |
| — | Barème de calcul | `bareme` | select |  | Référentiel (liste dynamique) |
| — | Réglementation | `reglementation` | select |  | Référentiel (liste dynamique) |
| — | Taux salarial | `tauxSal` | number (%) |  |  |
| — | Taux patronal | `tauxPat` | number (%) |  |  |
| — | Paramètres | `parametres` | text |  |  |
| — | Compte de tiers | `compteTiers` | text |  |  |
| — | Compte de charge 1 | `charge1` | text |  |  |
| — | Compte de charge 2 | `charge2` | text |  |  |

## Règles de gestion

- Ordre de priorité du calcul : réglementation > barème > taux.
- Part salariale déduite du net ; part patronale = charge employeur (n'apparaît pas dans le net).
- Valeurs par défaut Cameroun : CNPS PVID 4,2 % / 4,2 % plafonné 750 000 ; PF 7 % ; AT 1,75 % (groupe A) ; CFC 1 % / 1,5 % ; FNE 1 % ; CAC = 10 % IRPP. À valider avec la loi de finances en vigueur.

## Implémentation

- Model `Deduction(kind, attribution, code, label, beneficiary FK Partner, base FK, scale FK, rule FK, rate_employee, rate_employer, params, gl...)`.
- Engine: `amount = rule(ctx) if rule else scale.apply(base) if scale else base * rate/100`.

### Modèle Django (squelette)

```python
class Retenue(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Impôt", "Impôt"), ("Taxe", "Taxe"), ("Cotisation sociale", "Cotisation sociale"), ("Prêts / avances", "Prêts / avances")])
    attribution = models.CharField(max_length=40, choices=[("Manuel", "Manuel"), ("Automatique", "Automatique")])
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    beneficiaire = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Bénéficiaire
    base = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Base de calcul
    bareme = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Barème de calcul
    reglementation = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Réglementation
    taux_sal = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    taux_pat = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    parametres = models.CharField(max_length=120, blank=True, null=True)
    compte_tiers = models.CharField(max_length=120, blank=True, null=True)
    charge1 = models.CharField(max_length=120, blank=True, null=True)
    charge2 = models.CharField(max_length=120, blank=True, null=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/retenues/?search=&status=&ordering=&page=
POST   /api/hr/retenues/
GET    /api/hr/retenues/{id}/
PATCH  /api/hr/retenues/{id}/
DELETE /api/hr/retenues/{id}/
POST   /api/hr/retenues/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-retenues` (ou Next.js `app/conf/conf-retenues/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Partenaires, Assiettes de salaire, Barèmes, Réglementations
- Mène vers : Barèmes, Assiettes de salaire, Salaires
