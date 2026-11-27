# Réglementations

> Configuration · écran `regles-de-calcul-scriptables` · ancre de l'application : `index.html#conf-reglementations`

## Objectif

Moteur de règles : chaque réglementation est une petite fonction exécutée dans un bac à sable par le moteur de paie.

## Composition de l'écran

- Tableau : Code · Libellé · Barème · Actif · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Tester la formule, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Barème | `bareme` | texte |
| Actif | `actif` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Actif | `actif` | toggle |  |  |
| — | Barème | `bareme` | select |  | Référentiel (liste dynamique) |
| — | Paramètres (clé=valeur;…) | `parametres` | text |  |  |
| — | Code source | `source` | code |  | Variables : SALBASE, SALBRUT, SALIMP, SALCNPS, CNPS_SAL, ANCIENNETE, ENFANTS, p.<param>, bareme(code, x). |

## Règles de gestion

- Désactiver une réglementation ⇒ les rubriques liées valent 0 et un avertissement apparaît à la simulation.
- Le code est validé (parse) à l'enregistrement.

## Implémentation

- Model `Rule(code, label, active, scale FK null, params text, source text, version)`.
- Exécution côté serveur dans un interpréteur restreint (ex. `asteval` / `simpleeval` en Python) — jamais `eval` natif.
- Chaque bulletin stocke la version de règle utilisée pour l'audit.

### Modèle Django (squelette)

```python
class Reglementation(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    actif = models.BooleanField(default=False)
    bareme = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Barème
    parametres = models.CharField(max_length=120, blank=True, null=True)
    source = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/reglementations/?search=&status=&ordering=&page=
POST   /api/hr/reglementations/
GET    /api/hr/reglementations/{id}/
PATCH  /api/hr/reglementations/{id}/
DELETE /api/hr/reglementations/{id}/
POST   /api/hr/reglementations/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-reglementations` (ou Next.js `app/conf/conf-reglementations/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Avantages de salaire, Barèmes
- Mène vers : Avantages de salaire, Retenues sur salaire, Barèmes
