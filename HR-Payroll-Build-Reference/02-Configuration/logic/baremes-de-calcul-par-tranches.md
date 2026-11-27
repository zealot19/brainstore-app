# Barèmes

> Configuration · écran `baremes-de-calcul-par-tranches` · ancre de l'application : `index.html#conf-baremes`

## Objectif

Un barème = liste de plages [de, à] avec un coefficient (%) et un indice (montant fixe).

## Composition de l'écran

- Action « Configuration » : tableau éditable Plage 1 / Plage 2 / Coefficient / Indice + simulateur « Tester avec un montant ».
- Tableau : Code · Libellé · Tranches · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Configuration des plages, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Tranches | `tranches` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |

## Règles de gestion

- Plages continues, triées, sans chevauchement.
- Mode progressif (IRPP) : Σ sur chaque tranche de (min(x, à) − de) × coef %.
- Mode forfaitaire (RAV/TDL, coef = 0) : renvoie l'indice de la tranche contenant x.

## Implémentation

- Models `Scale(code, label)` + `ScaleBracket(scale FK, low, high, rate, fixed)`.
- `Scale.apply(x)` implémente les deux modes ; testé unitairement avec les cas limites de chaque tranche.

### Modèle Django (squelette)

```python
class Bareme(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/baremes/?search=&status=&ordering=&page=
POST   /api/hr/baremes/
GET    /api/hr/baremes/{id}/
PATCH  /api/hr/baremes/{id}/
DELETE /api/hr/baremes/{id}/
POST   /api/hr/baremes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-baremes` (ou Next.js `app/conf/conf-baremes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Retenues sur salaire, Réglementations
- Mène vers : Retenues sur salaire, Réglementations
