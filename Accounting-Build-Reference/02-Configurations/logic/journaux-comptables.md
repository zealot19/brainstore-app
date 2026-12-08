# Journaux comptables

> Configurations · écran `journaux-comptables` · ancre de l'application : `index.html#conf-journaux`

## Objectif

Journaux de l'existant (Code, Libellé, Agence, Imputation, Format, Taille, Dernier numéro, Comptes ; Fermer / Ouvrir / Gestionnaires).

## Composition de l'écran

- Tableau : Code · Libellé · Agence · Imputation · Comptes · Écritures · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Ouvert / Fermé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Fermer, Ouvrir, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Fermer, Ouvrir.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Agence | `agence` | texte |
| Imputation | `imputation` | chip |
| Comptes | `comptes` | texte |
| Écritures | `_n` (calculée) | num |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Imputation | `imputation` | seg |  | Manuel / Automatique · Automatique : alimenté par les imports des autres modules. |
| — | Comptes de contrepartie | `comptes` | text |  | Préfixes séparés par des virgules (ex. 5211). Vide = tous. |
| — | Format n° de pièce | `format` | text |  |  |
| — | Taille | `taille` | number |  |  |
| — | Dernier numéro | `dernierNo` | number |  |  |
| — | Gestionnaires | `gestionnaires` | chips |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Fermer | Ouvert | **Fermé** | Plus aucune écriture ne pourra être saisie dans ce journal. | — |
| Ouvrir | Fermé | **Ouvert** | — | — |

## Règles de gestion

- Code unique.
- Si « Comptes » est renseigné, chaque écriture du journal doit mouvementer au moins un compte commençant par l'un de ces préfixes (ex. le journal Banque Afriland mouvemente 5211).
- Un journal fermé refuse toute nouvelle écriture ; un journal mouvementé ne se supprime pas.
- N° de pièce du journal attribué à la validation (séquence sans trou).

## Implémentation

- Model `Journal(code, label, branch?, posting_mode, number_format, number_size, last_number, allowed_accounts[], status)` + M2M managers.

### Modèle Django (squelette)

```python
class Journaux(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    imputation = models.CharField(max_length=40, choices=[("Manuel", "Manuel"), ("Automatique", "Automatique")])
    comptes = models.CharField(max_length=120, blank=True, null=True)
    format = models.CharField(max_length=120, blank=True, null=True)
    taille = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    dernier_no = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    gestionnaires = models.ManyToManyField('Allowance', blank=True)
    status = FSMField(default="Ouvert", choices=[("Ouvert", "Ouvert"), ("Fermé", "Fermé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Ouvert"], target="Fermé")
    def close(self, by, note=""):
        AuditLog.record(self, by, "Fermer", note)

    @transition(field=status, source=["Fermé"], target="Ouvert")
    def open(self, by, note=""):
        AuditLog.record(self, by, "Ouvrir", note)
```

### API REST

```
GET    /api/acc/journaux/?search=&status=&ordering=&page=
POST   /api/acc/journaux/
GET    /api/acc/journaux/{id}/
PATCH  /api/acc/journaux/{id}/
DELETE /api/acc/journaux/{id}/
POST   /api/acc/journaux/{id}/close/        # Fermer
POST   /api/acc/journaux/{id}/open/        # Ouvrir
POST   /api/acc/journaux/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/conf/conf-journaux/` (templates) ou Next.js `app/conf/conf-journaux/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Opérations
- Mène vers : Opérations, Journal
