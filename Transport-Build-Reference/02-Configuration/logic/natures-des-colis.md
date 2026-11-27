# Natures des colis

> Configuration · écran `natures-des-colis` · ancre de l'application : `index.html#conf-natures`

## Objectif

Liste des natures de contenu (documents, denrées, fragile…).

## Composition de l'écran

- Tableau : Code · Libellé · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |

## Règles de gestion

- Code unique.

## Implémentation

- Model `ParcelNature(code, label)`.

### Modèle Django (squelette)

```python
class Nature(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/natures/?search=&status=&ordering=&page=
POST   /api/bus/natures/
GET    /api/bus/natures/{id}/
PATCH  /api/bus/natures/{id}/
DELETE /api/bus/natures/{id}/
POST   /api/bus/natures/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-natures` (ou Next.js `app/conf/conf-natures/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Colis
