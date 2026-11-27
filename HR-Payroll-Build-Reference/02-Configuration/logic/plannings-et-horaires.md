# Emploi du temps

> Configuration · écran `plannings-et-horaires` · ancre de l'application : `index.html#conf-emploi-du-temps`

## Objectif

Définit les heures normales ; au-delà = heures supplémentaires majorées (Paramétrage).

## Composition de l'écran

- Action de ligne « Horaires » : grille 7 jours × 4 plages (HHhMM-HHhMM).
- Tableau : Code · Libellé · Heures normales / sem. · Travail de nuit · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Horaires, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Heures normales / sem. | `heures` | num |
| Travail de nuit | `nuit` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Heures normales | `heures` | number (h) |  |  |
| — | Travail de nuit | `nuit` | toggle |  |  |

## Règles de gestion

- Plages au format HHhMM-HHhMM, sans chevauchement dans une journée.
- Total hebdomadaire calculé affiché ; avertir s'il diffère des heures normales.
- Code DEFAUT non supprimable.

## Implémentation

- Models `Schedule(code, label, weekly_hours, night_work)` + `ScheduleSlot(schedule FK, weekday, idx 1..4, start, end)`.

### Modèle Django (squelette)

```python
class Planning(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    heures = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    nuit = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/plannings/?search=&status=&ordering=&page=
POST   /api/hr/plannings/
GET    /api/hr/plannings/{id}/
PATCH  /api/hr/plannings/{id}/
DELETE /api/hr/plannings/{id}/
POST   /api/hr/plannings/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-emploi-du-temps` (ou Next.js `app/conf/conf-emploi-du-temps/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Postes, Fiche de présence
