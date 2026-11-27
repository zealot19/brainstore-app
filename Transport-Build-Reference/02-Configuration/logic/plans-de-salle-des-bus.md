# Plans des bus

> Configuration · écran `plans-de-salle-des-bus` · ancre de l'application : `index.html#conf-plans`

## Objectif

Plan de salle : chauffeur, porte, allée et sièges numérotés. Il sert au choix du siège à la vente.

## Composition de l'écran

- Action « Dessiner le plan » : grille éditable. Clic sur une case : siège → allée → chauffeur → porte → vide. Numérotation automatique de gauche à droite et d'avant en arrière.
- Dans l'existant, le plan est une simple liste « Numéro des sièges » (1,2,3…).
- Tableau : Code · Libellé · Sièges · Véhicules · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dessiner le plan, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Sièges | `sieges` | num |
| Véhicules | `_v` (calculée) | num |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |

## Règles de gestion

- Au moins un siège ; numéros uniques.
- Un plan utilisé par un véhicule ne peut pas être supprimé ; modifier le plan n'affecte pas les voyages déjà créés (copie du plan sur le voyage).

## Implémentation

- Model `SeatMap(code, label, layout JSONB [[cell]], seats_count)`.

### Modèle Django (squelette)

```python
class Charte(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/chartes/?search=&status=&ordering=&page=
POST   /api/bus/chartes/
GET    /api/bus/chartes/{id}/
PATCH  /api/bus/chartes/{id}/
DELETE /api/bus/chartes/{id}/
POST   /api/bus/chartes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-plans` (ou Next.js `app/conf/conf-plans/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Véhicules, Vente de billets
