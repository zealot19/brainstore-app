# Jours non-ouvrables

> Gestion des RH · écran `jours-feries-et-fermetures` · ancre de l'application : `index.html#rh-jours-non-ouvrables`

## Objectif

Calendrier des jours fériés légaux du Cameroun et fermetures exceptionnelles.

## Composition de l'écran

- Tableau : Date début · Date fin · Motif · Jours · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Date début | `debut` | date |
| Date fin | `fin` | date |
| Motif | `motif` | texte |
| Jours | `_j` (calculée) | num |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Date début | `debut` | date | Oui |  |
| — | Date fin | `fin` | date | Oui |  |
| — | Motif | `motif` | text | Oui |  |
| — | Commentaires | `commentaires` | textarea |  |  |

## Règles de gestion

- Fin ≥ Début.
- Les heures travaillées ces jours-là sont majorées du % « Jours non ouvrables » du Paramétrage.
- Fêtes religieuses mobiles (Aïd, Vendredi saint, Ascension) à saisir chaque année.

## Implémentation

- Model `Holiday(start, end, reason, comments)`; fonction utilitaire `working_days(start, end)`.

### Modèle Django (squelette)

```python
class Journo(TimeStampedModel):
    debut = models.DateField()
    fin = models.DateField()
    motif = models.CharField(max_length=120)
    commentaires = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/journo/?search=&status=&ordering=&page=
POST   /api/hr/journo/
GET    /api/hr/journo/{id}/
PATCH  /api/hr/journo/{id}/
DELETE /api/hr/journo/{id}/
POST   /api/hr/journo/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-jours-non-ouvrables` (ou Next.js `app/rh/rh-jours-non-ouvrables/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Fiche de présence
- Mène vers : Congés, Fiche de présence
