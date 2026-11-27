# Avantages de salaire

> Configuration · écran `rubriques-de-gains` · ancre de l'application : `index.html#conf-avantages`

## Objectif

Catalogue des gains. Permanent = reconduit chaque mois ; Variable = saisi au mois ; Automatique = calculé par une réglementation.

## Composition de l'écran

- Tableau : Code · Libellé · Type · Attribution · Permanent · Variable · Prorata · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Prime / Indemnité / Avantage en nature / Élément exceptionnel), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Type | `type` | texte |
| Attribution | `attribution` | chip |
| Permanent | `permanent` | bool |
| Variable | `variable` | bool |
| Prorata | `prorata` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type d'avantage | `type` | select |  | Salaire Base / Heure supplémentaire / Prime / Indemnité / Élément exceptionnel / Avantage en nature |
| — | Attribution | `attribution` | seg |  | Manuel / Automatique |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Base salaire | `base` | select |  | Mois / Semaine / Jour / Heure / Tâche |
| — | Permanent | `permanent` | toggle |  |  |
| — | Variable | `variable` | toggle |  |  |
| — | Prorata temporis | `prorata` | toggle |  | Réduit au prorata des jours payés. |
| — | Imposable | `imposable` | toggle |  |  |
| — | Réglementation (formule) | `reglementation` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Compte de tiers | `compteTiers` | text |  |  |
| — | Compte de charge 1 | `charge1` | text |  |  |
| — | Compte de charge 2 | `charge2` | text |  |  |

## Règles de gestion

- Code unique, non modifiable après première utilisation dans un bulletin.
- Attribution Automatique ⇒ réglementation obligatoire.
- Prorata = Oui ⇒ montant × jours payés / 30.

## Implémentation

- Model `Allowance(kind, attribution, code, label, period_unit, is_permanent, is_variable, prorata, taxable, rule FK null, gl_third, gl_charge1, gl_charge2)`.

### Modèle Django (squelette)

```python
class Avantage(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Salaire Base", "Salaire Base"), ("Heure supplémentaire", "Heure supplémentaire"), ("Prime", "Prime"), ("Indemnité", "Indemnité"), ("Élément exceptionnel", "Élément exceptionnel"), ("Avantage en nature", "Avantage en nature")])
    attribution = models.CharField(max_length=40, choices=[("Manuel", "Manuel"), ("Automatique", "Automatique")])
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    base = models.CharField(max_length=40, choices=[("Mois", "Mois"), ("Semaine", "Semaine"), ("Jour", "Jour"), ("Heure", "Heure"), ("Tâche", "Tâche")])
    permanent = models.BooleanField(default=False)
    variable = models.BooleanField(default=False)
    prorata = models.BooleanField(default=False)
    imposable = models.BooleanField(default=False)
    reglementation = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Réglementation (formule)
    compte_tiers = models.CharField(max_length=120, blank=True, null=True)
    charge1 = models.CharField(max_length=120, blank=True, null=True)
    charge2 = models.CharField(max_length=120, blank=True, null=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/avantages/?search=&status=&ordering=&page=
POST   /api/hr/avantages/
GET    /api/hr/avantages/{id}/
PATCH  /api/hr/avantages/{id}/
DELETE /api/hr/avantages/{id}/
POST   /api/hr/avantages/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-avantages` (ou Next.js `app/conf/conf-avantages/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Assiettes de salaire, Réglementations, Éléments de paie
- Mène vers : Éléments de paie, Assiettes de salaire, Réglementations
