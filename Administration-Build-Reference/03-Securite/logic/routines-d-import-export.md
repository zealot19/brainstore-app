# Import / Export

> Sécurité · écran `routines-d-import-export` · ancre de l'application : `index.html#sec-import-export`

## Objectif

Moteur générique de reprise de données (migration, chargements en masse) et d'export.

## Composition de l'écran

- Assistant 2 étapes : Routine (module, libellé, tables), Correspondance (en-têtes, colonne → champ, valeurs par défaut).
- « Importer un fichier » : dépôt CSV/XLSX → aperçu des 10 premières lignes → contrôle (erreurs par ligne) → import en mode « tout ou rien » ou « lignes valides seulement » → rapport.
- « Exporter » : génère un CSV avec les mêmes en-têtes.
- Tableau : Module · Libellé · Table principale · Colonnes · Dernière exécution · Actions.
- Barre d'outils : Rechercher, filtre segmenté (ADMIN / HRPAYROLL / BOOKING / BUSINESS / ACCOUNTING), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Importer un fichier, Exporter, Télécharger le modèle CSV, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire assistant en 2 étapes (Routine → Correspondance), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Module | `module` | texte |
| Libellé | `libelle` | texte |
| Table principale | `table` | code |
| Colonnes | `_c` (calculée) | num |
| Dernière exécution | `derniere` | date |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Routine | Module | `module` | select |  | Référentiel (liste dynamique) |
| Routine | Libellé | `libelle` | text | Oui |  |
| Routine | Table principale | `table` | text | Oui |  |
| Routine | Tables parents | `parents` | text |  | Séparées par des virgules. |
| Routine | Tables enfants | `enfants` | text |  |  |
| Correspondance | En-têtes du fichier (ordre des colonnes) | `entetes` | textarea | Oui |  |
| Correspondance | Correspondance colonne → champ | `champs` | mapping |  |  |
| Correspondance | Valeurs par défaut (table.champ=valeur, …) | `defauts` | textarea |  |  |

## Règles de gestion

- Chaque en-tête doit avoir une correspondance ou être ignoré explicitement.
- Les champs cibles doivent exister dans le catalogue de la table (pas de SQL libre).
- Valeurs par défaut : `now()`, `current_user`, constantes.
- Import exécuté dans une transaction ; sauvegarde automatique avant tout import > 1 000 lignes.
- Rapport d'import conservé 90 jours.

## Implémentation

- Models `ImportRoutine`, `ImportRoutineField`, `ImportJob(routine, file_key, mode, status, rows_total, rows_ok, rows_error, report_key)`.
- Les tables cibles passent par les serializers DRF des modules (validation métier), pas par des INSERT bruts.

### Modèle Django (squelette)

```python
class Routine(TimeStampedModel):
    module = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Module
    libelle = models.CharField(max_length=120)
    table = models.CharField(max_length=120)
    parents = models.CharField(max_length=120, blank=True, null=True)
    enfants = models.CharField(max_length=120, blank=True, null=True)
    entetes = models.TextField(blank=True)
    champs = models.CharField(max_length=120, blank=True, null=True)
    defauts = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/admin/routines/?search=&status=&ordering=&page=
POST   /api/admin/routines/
GET    /api/admin/routines/{id}/
PATCH  /api/admin/routines/{id}/
DELETE /api/admin/routines/{id}/
POST   /api/admin/routines/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/secu/sec-import-export` (ou Next.js `app/secu/sec-import-export/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Sauvegardes
