# Documents

> Configuration · écran `documents-des-vehicules` · ancre de l'application : `index.html#conf-documents`

## Objectif

Suivi réglementaire des documents de bord (bouton « Expirés » de l'existant = filtre d'état).

## Composition de l'écran

- Tableau : Véhicule · Document · N° · Délivré le · Expire le · État · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Valide / À renouveler / Expiré / Permanent), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Véhicule | `vehicule` | code |
| Document | `type` | texte |
| N° | `numero` | texte |
| Délivré le | `delivre` | date |
| Expire le | `expire` | date |
| État | `_st` (calculée) | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Véhicule | `vehicule` | select |  | Référentiel (liste dynamique) |
| — | Document | `type` | select |  | Carte grise / Assurance / Visite technique / Carte bleue / Patente / Licence de transport |
| — | N° du document | `numero` | text | Oui |  |
| — | Délivré le | `delivre` | date |  |  |
| — | Expire le | `expire` | date |  |  |

## Règles de gestion

- Expire le > Délivré le.
- Alerte 30 jours avant expiration (tableau de bord, notification).
- Document obligatoire expiré ⇒ véhicule non affectable et contrôle avant départ non conforme.

## Implémentation

- Model `VehicleDocument(vehicle, kind, number, issued_on, expires_on, attachment)`.

### Modèle Django (squelette)

```python
class Document(TimeStampedModel):
    vehicule = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Véhicule
    type = models.CharField(max_length=40, choices=[("Carte grise", "Carte grise"), ("Assurance", "Assurance"), ("Visite technique", "Visite technique"), ("Carte bleue", "Carte bleue"), ("Patente", "Patente"), ("Licence de transport", "Licence de transport")])
    numero = models.CharField(max_length=120)
    delivre = models.DateField(blank=True, null=True)
    expire = models.DateField(blank=True, null=True)
    status = FSMField(default="Valide", choices=[("Valide", "Valide"), ("À renouveler", "À renouveler"), ("Expiré", "Expiré"), ("Permanent", "Permanent")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/documents/?search=&status=&ordering=&page=
POST   /api/bus/documents/
GET    /api/bus/documents/{id}/
PATCH  /api/bus/documents/{id}/
DELETE /api/bus/documents/{id}/
POST   /api/bus/documents/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-documents` (ou Next.js `app/conf/conf-documents/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Véhicules, Contrôle avant départ
- Mène vers : Véhicules, Contrôle avant départ
