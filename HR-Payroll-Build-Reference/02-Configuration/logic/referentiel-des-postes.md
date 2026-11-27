# Postes

> Configuration · écran `referentiel-des-postes` · ancre de l'application : `index.html#conf-postes`

## Objectif

Référentiel des postes. La catégorie donne le salaire de base minimum quand « Salaire auto » est activé.

## Composition de l'écran

- Tableau : Code · Libellé · Catégorie · Emploi du temps · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Catégorie | `categorie` | texte |
| Emploi du temps | `planning` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Catégorie | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Emploi du temps | `planning` | select |  | Référentiel (liste dynamique) |
| — | Tâches | `taches` | textarea |  |  |

## Règles de gestion

- Code unique.
- Si Paramétrage › Salaire auto = Oui, le contrat propose le salaire de la catégorie du poste.

## Implémentation

- Model `Position(code, label, category FK SalaryGrid null, schedule FK, tasks text)`.

### Modèle Django (squelette)

```python
class Poste(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie
    planning = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Emploi du temps
    taches = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/postes/?search=&status=&ordering=&page=
POST   /api/hr/postes/
GET    /api/hr/postes/{id}/
PATCH  /api/hr/postes/{id}/
DELETE /api/hr/postes/{id}/
POST   /api/hr/postes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-postes` (ou Next.js `app/conf/conf-postes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Départements, Emploi du temps, Promotions
- Mène vers : Personnel employé, Promotions
