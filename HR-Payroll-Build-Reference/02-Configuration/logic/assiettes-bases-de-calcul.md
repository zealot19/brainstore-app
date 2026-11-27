# Assiettes de salaire

> Configuration · écran `assiettes-bases-de-calcul` · ancre de l'application : `index.html#conf-assiettes`

## Objectif

Une assiette = Σ des avantages cochés, plafonnée. Les retenues se calculent sur une assiette.

## Composition de l'écran

- Tableau : Code · Libellé · Plafond · Éléments inclus · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Plafond | `plafond` | money |
| Éléments inclus | `avantages` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Plafond | `plafond` | money |  |  |
| — | Avantages de salaire inclus | `avantages` | chips |  | Référentiel (liste dynamique) |

## Règles de gestion

- Assiette = min(Σ montants des avantages inclus, plafond si renseigné).
- Les assiettes système (SALBASE, SALBRUT, SALCNPS, SALIMP…) ne sont pas supprimables.

## Implémentation

- Model `Base(code, label, ceiling null, items M2M Allowance)`.
- Moteur : `base_amount(code) = min(sum(lines[i] for i in base.items), base.ceiling or ∞)`.

### Modèle Django (squelette)

```python
class Assiette(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    plafond = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    avantages = models.ManyToManyField('Allowance', blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/assiettes/?search=&status=&ordering=&page=
POST   /api/hr/assiettes/
GET    /api/hr/assiettes/{id}/
PATCH  /api/hr/assiettes/{id}/
DELETE /api/hr/assiettes/{id}/
POST   /api/hr/assiettes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-assiettes` (ou Next.js `app/conf/conf-assiettes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Avantages de salaire, Retenues sur salaire
- Mène vers : Avantages de salaire, Retenues sur salaire
