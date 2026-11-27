# Types de contrat

> Configuration · écran `types-de-contrat` · ancre de l'application : `index.html#conf-types-contrat`

## Objectif

Détermine si un contrat a une date de fin et combien de fois il peut être renouvelé.

## Composition de l'écran

- Tableau : Code · Libellé · Type · Période · Renouvellement · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Type | `type` | chip |
| Période | `nbMois` | texte |
| Renouvellement | `renouvellement` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Type | `type` | seg |  | Permanent / Temporaire |
| — | Nombre de mois | `nbMois` | number |  | Affiché selon un autre champ |
| — | Renouvellement | `renouvellement` | select |  | Aucun / 1 fois / 2 fois / Illimité |

## Règles de gestion

- Type Permanent ⇒ pas de date de fin.
- Type Temporaire avec Nb mois ⇒ date de fin proposée = début + Nb mois − 1 jour.
- Un CDD ne peut être renouvelé que le nombre de fois indiqué ; au‑delà il doit être requalifié en CDI (Code du travail camerounais, art. 25).

## Implémentation

- Model `ContractType(code, label, kind enum, months null, renewals)`.

### Modèle Django (squelette)

```python
class Typecont(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    type = models.CharField(max_length=40, choices=[("Permanent", "Permanent"), ("Temporaire", "Temporaire")])
    nb_mois = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    renouvellement = models.CharField(max_length=40, choices=[("Aucun", "Aucun"), ("1 fois", "1 fois"), ("2 fois", "2 fois"), ("Illimité", "Illimité")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/typecont/?search=&status=&ordering=&page=
POST   /api/hr/typecont/
GET    /api/hr/typecont/{id}/
PATCH  /api/hr/typecont/{id}/
DELETE /api/hr/typecont/{id}/
POST   /api/hr/typecont/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-types-contrat` (ou Next.js `app/conf/conf-types-contrat/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Personnel employé
