# Agences

> Configuration · écran `agences-et-sites` · ancre de l'application : `index.html#conf-agences`

## Objectif

Référentiel partagé par tous les modules (G-Booking, G-HR, G-Business…).

## Composition de l'écran

- Tableau : Sigle · Nom · Ville · Téléphone · Utilisateurs · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Active / Inactive), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Fermer l'agence, Rouvrir, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Fermer l'agence, Rouvrir.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Sigle | `cigle` | code |
| Nom | `nom` | texte |
| Ville | `ville` | texte |
| Téléphone | `telephone` | texte |
| Utilisateurs | `_u` (calculée) | num |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Sigle de l'agence | `cigle` | text | Oui |  |
| — | Nom de l'agence | `nom` | text | Oui |  |
| — | Pays | `pays` | select |  | Cameroun / Tchad / RCA / Gabon |
| — | Ville | `ville` | text | Oui |  |
| — | Téléphone | `telephone` | text |  |  |
| — | E-mail | `email` | email |  |  |
| — | Adresse | `adresse` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Fermer l'agence | Active | **Inactive** | Les utilisateurs rattachés ne pourront plus y travailler. | — |
| Rouvrir | Inactive | **Active** | — | — |

## Règles de gestion

- Sigle unique, majuscules.
- Non supprimable (historique) : fermer l'agence.
- Dans l'existant, la création n'est pas proposée à l'écran (liée à la licence) ; la proposition l'autorise sous droit « Agences › Créer », dans la limite du nombre d'agences sous licence.

## Implémentation

- Model `Branch` (déjà utilisé par G-HR : `core_branch`).

### Modèle Django (squelette)

```python
class Agence(TimeStampedModel):
    cigle = models.CharField(max_length=120)
    nom = models.CharField(max_length=120)
    pays = models.CharField(max_length=40, choices=[("Cameroun", "Cameroun"), ("Tchad", "Tchad"), ("RCA", "RCA"), ("Gabon", "Gabon")])
    ville = models.CharField(max_length=120)
    telephone = models.CharField(max_length=120, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    adresse = models.TextField(blank=True)
    status = FSMField(default="Active", choices=[("Active", "Active"), ("Inactive", "Inactive")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Active"], target="Inactive")
    def close(self, by, note=""):
        AuditLog.record(self, by, "Fermer l'agence", note)

    @transition(field=status, source=["Inactive"], target="Active")
    def open(self, by, note=""):
        AuditLog.record(self, by, "Rouvrir", note)
```

### API REST

```
GET    /api/admin/agences/?search=&status=&ordering=&page=
POST   /api/admin/agences/
GET    /api/admin/agences/{id}/
PATCH  /api/admin/agences/{id}/
DELETE /api/admin/agences/{id}/
POST   /api/admin/agences/{id}/close/        # Fermer l'agence
POST   /api/admin/agences/{id}/open/        # Rouvrir
POST   /api/admin/agences/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-agences` (ou Next.js `app/conf/conf-agences/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Utilisateurs
- Mène vers : Utilisateurs, Modèles de documents
