# Commissions

> Configuration · écran `commissions-partenaires` · ancre de l'application : `index.html#conf-commissions`

## Objectif

Règles de commission par critères (le plus précis l'emporte).

## Composition de l'écran

- Tableau : Trajet · Catégorie · Partenaire · Véhicule · Priorité · Taux · Actif · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Trajet | `trajet` | texte |
| Catégorie | `categorie` | texte |
| Partenaire | `partenaire` | texte |
| Véhicule | `vehicule` | texte |
| Priorité | `priorite` | num |
| Taux | `taux` | texte |
| Actif | `actif` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Trajet | `trajet` | select |  | Référentiel (liste dynamique) |
| — | Station départ | `depart` | select |  | Référentiel (liste dynamique) |
| — | Station arrivée | `arrivee` | select |  | Référentiel (liste dynamique) |
| — | Catégorie tarifaire | `categorie` | select |  | Référentiel (liste dynamique) |
| — | Partenaire | `partenaire` | select |  | Référentiel (liste dynamique) |
| — | Plan de bus | `charte` | select |  | Référentiel (liste dynamique) |
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) |
| — | Priorité | `priorite` | number |  | 1 = la plus forte. |
| — | Taux | `taux` | number (%) | Oui |  |
| — | Actif | `actif` | toggle |  |  |

## Règles de gestion

- Sélection : règles actives dont chaque critère est vide (« Tous ») ou égal au voyage ; tri par priorité croissante puis nombre de critères renseignés décroissant ; la première s'applique.
- Commission = recette brute du voyage × taux. Recette nette partenaire = recette brute − commission − frais de route.

## Implémentation

- Model `CommissionRule(route?, from?, to?, fare_class?, partner?, seat_map?, vehicle?, brand?, type?, priority, rate, active)`.

### Modèle Django (squelette)

```python
class Commission(TimeStampedModel):
    trajet = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Trajet
    depart = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station départ
    arrivee = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Station arrivée
    categorie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Catégorie tarifaire
    partenaire = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Partenaire
    charte = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Plan de bus
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    priorite = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    taux = models.DecimalField(max_digits=10, decimal_places=2)
    actif = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/commissions/?search=&status=&ordering=&page=
POST   /api/bus/commissions/
GET    /api/bus/commissions/{id}/
PATCH  /api/bus/commissions/{id}/
DELETE /api/bus/commissions/{id}/
POST   /api/bus/commissions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-commissions` (ou Next.js `app/conf/conf-commissions/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Partenaires
- Mène vers : Voyages, Partenaires
