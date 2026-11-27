# Sauvegardes

> Sécurité · écran `points-de-restauration` · ancre de l'application : `index.html#sec-sauvegardes`

## Objectif

Sauvegardes manuelles et automatiques (planifiées par module dans Modules › Configuration) et restauration.

## Composition de l'écran

- Nouvelle sauvegarde : Module + Type → tâche asynchrone avec progression.
- Importer : déposer une archive de sauvegarde (.bsk) produite par une autre instance.
- Actions de ligne : Télécharger, Restaurer, Supprimer.
- Tableau : Date · Module · Type · Version · Taille · Origine · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Terminée / En cours / Échouée), Recharger, Nouveau, Importer.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Télécharger, Restaurer, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Date | `date` | datetime |
| Module | `module` | texte |
| Type | `type` | chip |
| Version | `version` | code |
| Taille | `taille` | num |
| Origine | `origine` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Module | `module` | select |  | Référentiel (liste dynamique) |
| — | Type | `type` | seg |  | Données / Fichiers |

## Règles de gestion

- Une seule sauvegarde en cours par module.
- Restaurer exige : saisie du nom du module, une sauvegarde de sécurité automatique juste avant, la mise en maintenance du module pendant l'opération.
- Restauration impossible si la version de la sauvegarde ≠ version installée (proposer la mise à jour).
- Archives chiffrées (AES-256) et signées (SHA-256) ; rétention : 30 dernières par module + 12 mensuelles.
- Espace consommé compté dans le quota du module.

## Implémentation

- Model `Backup(module, kind DATA|FILES, version, size_bytes, origin MANUAL|SCHEDULED|PRE_UPDATE|PRE_RESTORE, status, file_key, checksum)` ; tâche Celery `pg_dump --schema=<module>` / tar des fichiers vers S3.

### Modèle Django (squelette)

```python
class Sauvegarde(TimeStampedModel):
    module = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Module
    type = models.CharField(max_length=40, choices=[("Données", "Données"), ("Fichiers", "Fichiers")])
    status = FSMField(default="Terminée", choices=[("Terminée", "Terminée"), ("En cours", "En cours"), ("Échouée", "Échouée"), ("Restaurée", "Restaurée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/admin/sauvegardes/?search=&status=&ordering=&page=
POST   /api/admin/sauvegardes/
GET    /api/admin/sauvegardes/{id}/
PATCH  /api/admin/sauvegardes/{id}/
DELETE /api/admin/sauvegardes/{id}/
POST   /api/admin/sauvegardes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/secu/sec-sauvegardes` (ou Next.js `app/secu/sec-sauvegardes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Modules, Import / Export
- Mène vers : Modules
