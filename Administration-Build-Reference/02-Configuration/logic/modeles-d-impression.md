# Modèles de documents

> Configuration · écran `modeles-d-impression` · ancre de l'application : `index.html#conf-modeles`

## Objectif

Bibliothèque de gabarits HTML utilisés par la génération PDF de tous les modules.

## Composition de l'écran

- Assistant 3 étapes : Document, Mise en page, Accès (double liste d'utilisateurs → puces).
- Action « Éditer le fichier » : éditeur de code à gauche, aperçu en direct à droite, liste des variables disponibles.
- Tableau : Type · Module · Libellé · Dimensions (px) · Agence · Actions.
- Barre d'outils : Rechercher, filtre segmenté (ADMIN / HRPAYROLL / BOOKING / BUSINESS / ACCOUNTING), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Éditer le fichier, Aperçu, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire assistant en 3 étapes (Document → Mise en page → Accès), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | code |
| Module | `module` | texte |
| Libellé | `libelle` | texte |
| Dimensions (px) | `_dim` (calculée) | texte |
| Agence | `agence` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Document | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| Document | Module | `module` | select |  | Référentiel (liste dynamique) |
| Document | Type de document | `type` | select | Oui | Référentiel (liste dynamique) |
| Document | Libellé | `libelle` | text | Oui |  |
| Document | Créer à partir de | `depuis` | select |  | Référentiel (liste dynamique) |
| Mise en page | En-tête de page | `entete` | select |  | Référentiel (liste dynamique) |
| Mise en page | Pied de page | `pied` | select |  | Référentiel (liste dynamique) |
| Mise en page | Paramètres (clé=valeur;…) | `parametres` | textarea |  | orientation, marges, police, copies… |
| Mise en page | Largeur | `largeur` | number (px) | Oui |  |
| Mise en page | Longueur | `longueur` | number (px) | Oui |  |
| Accès | Utilisateurs autorisés (vide = tous) | `utilisateurs` | chips |  | Référentiel (liste dynamique) |

## Règles de gestion

- Le type de document dépend du module choisi.
- « Créer à partir de » copie le fichier source du modèle choisi.
- Plusieurs modèles peuvent exister pour un même type : l'agence et les utilisateurs autorisés déterminent celui qui s'applique (agence spécifique > toutes agences).
- Dimensions > 0 ; 96 px = 2,54 cm.

## Implémentation

- Model `DocumentTemplate(company, branch null, module, doc_type, label, header FK self, footer FK self, params, width_px, height_px, source text, version)` + M2M users.
- Rendu : Jinja2 (sandbox) → HTML → WeasyPrint PDF.

### Modèle Django (squelette)

```python
class Modele(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    module = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Module
    type = models.ForeignKey(..., on_delete=models.PROTECT)  # Type de document
    libelle = models.CharField(max_length=120)
    depuis = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Créer à partir de
    entete = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # En-tête de page
    pied = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Pied de page
    parametres = models.TextField(blank=True)
    largeur = models.DecimalField(max_digits=10, decimal_places=2)
    longueur = models.DecimalField(max_digits=10, decimal_places=2)
    utilisateurs = models.ManyToManyField('Allowance', blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/admin/modeles/?search=&status=&ordering=&page=
POST   /api/admin/modeles/
GET    /api/admin/modeles/{id}/
PATCH  /api/admin/modeles/{id}/
DELETE /api/admin/modeles/{id}/
POST   /api/admin/modeles/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-modeles` (ou Next.js `app/conf/conf-modeles/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage, Agences
- Mène vers : Paramétrage
