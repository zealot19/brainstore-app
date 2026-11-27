# Types de dépense

> Configuration · écran `types-de-depense-salariale` · ancre de l'application : `index.html#conf-types-depense`

## Objectif

Types utilisés par les Paiements et la Fiche des dépenses.

## Composition de l'écran

- Tableau : Libellé · Compte · Origine · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Libellé | `libelle` | texte |
| Compte | `compte` | code |
| Origine | `systeme` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Libellé | `libelle` | text | Oui |  |
| — | Compte comptable | `compte` | text | Oui |  |

## Règles de gestion

- Les types Système (salaires, congés, missions, formations, prêts) ne sont pas supprimables : seul Modifier est proposé.

## Implémentation

- Model `ExpenseType(label, gl_account, is_system)`.

### Modèle Django (squelette)

```python
class Depense(TimeStampedModel):
    libelle = models.CharField(max_length=120)
    compte = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/depenses/?search=&status=&ordering=&page=
POST   /api/hr/depenses/
GET    /api/hr/depenses/{id}/
PATCH  /api/hr/depenses/{id}/
DELETE /api/hr/depenses/{id}/
POST   /api/hr/depenses/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-types-depense` (ou Next.js `app/conf/conf-types-depense/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Paiements, Fiche des dépenses
