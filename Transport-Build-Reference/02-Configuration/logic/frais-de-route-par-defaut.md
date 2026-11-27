# Frais de route

> Configuration · écran `frais-de-route-par-defaut` · ancre de l'application : `index.html#conf-frais-route`

## Objectif

Frais de route proposés automatiquement à la création du voyage (Frais route = Automatique).

## Composition de l'écran

- Tableau : Type de frais · Trajet · Catégorie · Partenaire · Véhicule · Priorité · Montant · Actif · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type de frais | `type` | code |
| Trajet | `trajet` | texte |
| Catégorie | `categorie` | texte |
| Partenaire | `partenaire` | texte |
| Véhicule | `vehicule` | texte |
| Priorité | `priorite` | num |
| Montant | `montant` | money |
| Actif | `actif` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type de frais | `type` | select |  | Référentiel (liste dynamique) |
| — | Trajet | `trajet` | select |  | Référentiel (liste dynamique) |
| — | Station départ | `depart` | select |  | Référentiel (liste dynamique) |
| — | Station arrivée | `arrivee` | select |  | Référentiel (liste dynamique) |
| — | Catégorie tarifaire | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Partenaire | `partenaire` | select |  | Référentiel (liste dynamique) |
| — | Plan de bus | `charte` | select |  | Référentiel (liste dynamique) |
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) |
| — | Priorité | `priorite` | number |  | 1 = la plus forte. |
| — | Montant | `montant` | money | Oui |  |
| — | Actif | `actif` | toggle |  |  |

## Règles de gestion

- Même sélection par critères que les commissions, par type de frais.
- À la création du voyage en mode automatique, une opération « Frais de route » est créée en brouillon par type de frais, sur la caisse choisie.

## Implémentation

- Model `RoadFeeRule(type, criteria…, priority, amount, active)`.

### Modèle Django (squelette)

```python
class Fraisroute(TimeStampedModel):
    type = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Type de frais
    trajet = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trajet
    depart = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station départ
    arrivee = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station arrivée
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie tarifaire
    partenaire = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Partenaire
    charte = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Plan de bus
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    priorite = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    actif = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/fraisroutes/?search=&status=&ordering=&page=
POST   /api/bus/fraisroutes/
GET    /api/bus/fraisroutes/{id}/
PATCH  /api/bus/fraisroutes/{id}/
DELETE /api/bus/fraisroutes/{id}/
POST   /api/bus/fraisroutes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-frais-route` (ou Next.js `app/conf/conf-frais-route/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Voyages, Opérations
