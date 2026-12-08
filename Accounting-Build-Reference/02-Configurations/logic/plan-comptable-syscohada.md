# Plan comptable

> Configurations · écran `plan-comptable-syscohada` · ancre de l'application : `index.html#conf-plan`

## Objectif

Plan comptable hiérarchique : classe (1 chiffre), compte principal (2), divisionnaire (3), sous-comptes (4 et plus). Seuls les comptes finaux (sans sous-compte) reçoivent des écritures.

## Composition de l'écran

- Filtre par classe (1 à 8), recherche par numéro ou intitulé.
- Soldes : débit, crédit et solde des écritures validées de l'exercice courant, cumulés pour les comptes parents.
- Fermer / Ouvrir (sélection multiple) : verrouille l'imputation.
- Création en série : préfixe + nombre + numéro de début (ex. comptes clients 4111001 à 4111050), comme l'existant (Nombre à créer, Préfixe, Numéro début).
- Tableau : Numéro · Intitulé · Niveau · Agence · Débit · Crédit · Solde · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (1 / 2 / 3 / 4 / 5 / 6 / 7 / 8), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Relevé du compte, Créer un sous-compte, Fermer le compte, Ouvrir le compte, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Fermer le compte, Ouvrir le compte.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Numéro | `numero` | acct |
| Intitulé | `nom` | texte |
| Niveau | `_lvl` (calculée) | texte |
| Agence | `agence` | texte |
| Débit | `_d` (calculée) | money |
| Crédit | `_c` (calculée) | money |
| Solde | `_s` (calculée) | solde |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Numéro de compte | `numero` | text | Oui | Chiffres uniquement ; le compte parent doit exister. |
| — | Intitulé | `nom` | text | Oui |  |
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Solde initial (+ débit, − crédit) | `soldeInit` | money |  |  |
| — | Créer une série de sous-comptes | `serie` | toggle |  |  |
| — | Nombre à créer | `nbre` | number |  | Affiché selon un autre champ |
| — | Numéro de début | `debutSerie` | number |  | Ex. 4011 + 001 → 4011001, 4011002… · Affiché selon un autre champ |
| — | Description | `description` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Fermer le compte | Ouvert | **Fermé** | Plus aucune écriture ne pourra être imputée sur ce compte ni sur ses sous-comptes. | — |
| Ouvrir le compte | Fermé | **Ouvert** | — | — |

## Règles de gestion

- Numéro unique, chiffres uniquement, commence par le numéro d'un compte parent existant (sauf classe).
- Un compte mouvementé ou ayant des sous-comptes ne peut pas être supprimé.
- Créer un sous-compte sous un compte déjà mouvementé est refusé (les écritures resteraient sur un compte non final).
- Solde initial : réservé aux reprises ; en régime normal les soldes d'ouverture viennent des à-nouveaux.

## Implémentation

- Model `Account(number, label, branch?, opening_balance, status, description)` ; `class_digit`, `level` et `is_leaf` calculés.
- Index trigramme sur number/label pour l'autocomplétion de la saisie.

### Modèle Django (squelette)

```python
class Compte(TimeStampedModel):
    numero = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    solde_init = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    serie = models.BooleanField(default=False)
    nbre = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    debut_serie = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    description = models.TextField(blank=True)
    status = FSMField(default="Ouvert", choices=[("Ouvert", "Ouvert"), ("Fermé", "Fermé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Ouvert"], target="Fermé")
    def lock(self, by, note=""):
        AuditLog.record(self, by, "Fermer le compte", note)

    @transition(field=status, source=["Fermé"], target="Ouvert")
    def unlock(self, by, note=""):
        AuditLog.record(self, by, "Ouvrir le compte", note)
```

### API REST

```
GET    /api/acc/comptes/?search=&status=&ordering=&page=
POST   /api/acc/comptes/
GET    /api/acc/comptes/{id}/
PATCH  /api/acc/comptes/{id}/
DELETE /api/acc/comptes/{id}/
POST   /api/acc/comptes/{id}/lock/        # Fermer le compte
POST   /api/acc/comptes/{id}/unlock/        # Ouvrir le compte
POST   /api/acc/comptes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/conf/conf-plan/` (templates) ou Next.js `app/conf/conf-plan/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Relevé de compte, Balance, Opérations
