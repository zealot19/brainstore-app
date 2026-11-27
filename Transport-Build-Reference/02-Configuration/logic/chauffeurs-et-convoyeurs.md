# Personnels navigants

> Configuration · écran `chauffeurs-et-convoyeurs` · ancre de l'application : `index.html#conf-personnels`

## Objectif

Équipages des voyages (lien possible avec la fiche Personnel de G-HR).

## Composition de l'écran

- Tableau : Nom · Poste · Téléphone · Permis · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Chauffeur / Convoyeur / Moto boy), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Nom | `nom` | texte |
| Poste | `poste` | chip |
| Téléphone | `telephone` | texte |
| Permis | `permis` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Nom | `nom` | text | Oui |  |
| — | Sexe | `sexe` | seg |  | Masculin / Féminin |
| — | Poste | `poste` | select |  | Chauffeur / Convoyeur / Moto boy |
| — | Téléphone | `telephone` | text | Oui |  |
| — | N° pièce | `piece` | text |  |  |
| — | Permis de conduire | `permis` | text |  | Affiché selon un autre champ |
| — | Statut | `statut` | seg |  | Actif / Inactif |
| — | Adresse | `adresse` | textarea |  |  |

## Règles de gestion

- Chauffeur : permis obligatoire (catégorie D pour > 8 places).
- Un même chauffeur ne peut pas être sur deux voyages qui se chevauchent.

## Implémentation

- Model `CrewMember(name, sex, role, phone, id_no, licence_no, status, hr_person FK null)`.

### Modèle Django (squelette)

```python
class Personnel(TimeStampedModel):
    nom = models.CharField(max_length=120)
    sexe = models.CharField(max_length=40, choices=[("Masculin", "Masculin"), ("Féminin", "Féminin")])
    poste = models.CharField(max_length=40, choices=[("Chauffeur", "Chauffeur"), ("Convoyeur", "Convoyeur"), ("Moto boy", "Moto boy")])
    telephone = models.CharField(max_length=120)
    piece = models.CharField(max_length=120, blank=True, null=True)
    permis = models.CharField(max_length=120, blank=True, null=True)
    statut = models.CharField(max_length=40, choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    adresse = models.TextField(blank=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/personnels/?search=&status=&ordering=&page=
POST   /api/bus/personnels/
GET    /api/bus/personnels/{id}/
PATCH  /api/bus/personnels/{id}/
DELETE /api/bus/personnels/{id}/
POST   /api/bus/personnels/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-personnels` (ou Next.js `app/conf/conf-personnels/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Planification, Voyages
