# Banques

> Trésorerie · écran `comptes-bancaires-et-mobile-money` · ancre de l'application : `index.html#tres-banques`

## Objectif

Banques de l'existant (dont MTN Mobile Money).

## Composition de l'écran

- Tableau : Code · Désignation · Agence · RIB · Solde · Actif · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `designation` | texte |
| Agence | `agence` | texte |
| RIB | `rib` | texte |
| Solde | `solde` | money, total en pied |
| Actif | `actif` | bool |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Désignation | `designation` | text | Oui |  |
| — | Compte comptable | `compte` | text |  |  |
| — | RIB / n° marchand | `rib` | text |  |  |
| — | Solde minimal | `soldeMin` | money |  |  |
| — | Actif | `actif` | toggle |  |  |
| — | Principal | `principal` | toggle |  |  |

## Règles de gestion

- Code unique ; RIB 23 caractères (format CEMAC) pour une banque.
- Paiements Mobile Money à la vente : imputés au compte marchand correspondant.

## Implémentation

- Même modèle que les caisses (`Treasury` kind BANK) + coordonnées bancaires (code banque, agence, compte, clé, SWIFT, IBAN).

### Modèle Django (squelette)

```python
class Banque(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120)
    designation = models.CharField(max_length=120)
    compte = models.CharField(max_length=120, blank=True, null=True)
    rib = models.CharField(max_length=120, blank=True, null=True)
    solde_min = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    actif = models.BooleanField(default=False)
    principal = models.BooleanField(default=False)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/banques/?search=&status=&ordering=&page=
POST   /api/bus/banques/
GET    /api/bus/banques/{id}/
PATCH  /api/bus/banques/{id}/
DELETE /api/bus/banques/{id}/
POST   /api/bus/banques/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/tres/tres-banques` (ou Next.js `app/tres/tres-banques/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Caisses et banques
- Mène vers : Opérations
