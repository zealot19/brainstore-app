# Profils

> Sécurité · écran `profils-et-privileges` · ancre de l'application : `index.html#sec-profils`

## Objectif

Contrôle d'accès à trois niveaux : Module → Fonction (écran) → Privilège (action).

## Composition de l'écran

- Action « Privilèges » : éditeur en arborescence. À gauche les modules (interrupteur), au centre les fonctions du module (cases), à droite les privilèges de la fonction (puces) ; « Tout cocher » à chaque niveau ; compteur de droits.
- Dans l'existant ce même éditeur passe par une liste « Que voulez-vous faire ? » (Éditer les modules / fonctions / privilèges) et des doubles listes.
- Tableau : Désignation · Description · Modules · Utilisateurs · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Privilèges, Désactiver, Réactiver, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Désactiver, Réactiver.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Désignation | `nom` | texte |
| Description | `description` | texte |
| Modules | `_m` (calculée) | texte |
| Utilisateurs | `_u` (calculée) | num |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Nom du profil | `nom` | text | Oui |  |
| — | Statut | `statut` | seg |  | Actif / Inactif |
| — | Description | `description` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Désactiver | Actif | **Inactif** | Les utilisateurs perdent immédiatement les droits de ce profil. | — |
| Réactiver | Inactif | **Actif** | — | — |

## Règles de gestion

- Retirer un module retire ses fonctions et privilèges.
- Un utilisateur cumule les droits de tous ses profils actifs (union).
- Un profil utilisé ne peut pas être supprimé : le désactiver.
- Les fonctions et privilèges sont déclarés par chaque module à son installation (catalogue).

## Implémentation

- Models `Profile`, `ModuleCatalog`, `FunctionCatalog(module, code, label)`, `PrivilegeCatalog(function, code, label)`, `ProfileModule`, `ProfileFunction`, `ProfilePrivilege`.
- Vérification : `user.has_priv('HRPAYROLL.salaires.validate')` mis en cache Redis par utilisateur, invalidé à chaque modification.

### Modèle Django (squelette)

```python
class Profil(TimeStampedModel):
    nom = models.CharField(max_length=120)
    statut = models.CharField(max_length=40, choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    description = models.TextField(blank=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Actif"], target="Inactif")
    def off(self, by, note=""):
        AuditLog.record(self, by, "Désactiver", note)

    @transition(field=status, source=["Inactif"], target="Actif")
    def on(self, by, note=""):
        AuditLog.record(self, by, "Réactiver", note)
```

### API REST

```
GET    /api/admin/profils/?search=&status=&ordering=&page=
POST   /api/admin/profils/
GET    /api/admin/profils/{id}/
PATCH  /api/admin/profils/{id}/
DELETE /api/admin/profils/{id}/
POST   /api/admin/profils/{id}/off/        # Désactiver
POST   /api/admin/profils/{id}/on/        # Réactiver
POST   /api/admin/profils/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/secu/sec-profils` (ou Next.js `app/secu/sec-profils/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Utilisateurs, Modules
- Mène vers : Utilisateurs, Modules
