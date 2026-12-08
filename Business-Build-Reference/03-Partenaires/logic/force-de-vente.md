# Commerciaux

> Partenaires · écran `force-de-vente` · ancre de l'application : `index.html#part-commerciaux`

## Objectif

Commerciaux de l'existant (Edition Commercial).

## Composition de l'écran

- Tableau : Code · Nom et prénom · Agence · Téléphone · Clients · CA de l'année · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Nom et prénom | `_n` (calculée) | texte |
| Agence | `agence` | texte |
| Téléphone | `telephone` | texte |
| Clients | `_cl` (calculée) | num |
| CA de l'année | `_ca` (calculée) | money |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text |  |  |
| — | Nom | `nom` | text | Oui |  |
| — | Prénom | `prenom` | text |  |  |
| — | Téléphone | `telephone` | text |  |  |
| — | E-mail | `email` | email |  |  |
| — | Adresse | `adresse` | textarea |  |  |

## Règles de gestion

- Un client peut être rattaché à un commercial ; le relevé commercial agrège ses clients.

## Implémentation

- Model `SalesRep(code, last_name, first_name, phone, email, branch)`.

### Modèle Django (squelette)

```python
class Commerciaux(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    prenom = models.CharField(max_length=120, blank=True, null=True)
    telephone = models.CharField(max_length=120, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    adresse = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/commerciaux/?search=&status=&ordering=&page=
POST   /api/biz/commerciaux/
GET    /api/biz/commerciaux/{id}/
PATCH  /api/biz/commerciaux/{id}/
DELETE /api/biz/commerciaux/{id}/
POST   /api/biz/commerciaux/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/part/part-commerciaux/` (templates) ou Next.js `app/part/part-commerciaux/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Clients, Partenaires
