# Fournisseurs

> Partenaires · écran `fiches-fournisseurs` · ancre de l'application : `index.html#part-fournisseurs`

## Objectif

Fiches fournisseurs.

## Composition de l'écran

- Tableau : Code · Désignation · Agence · Téléphone · Dette · Délai · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Morale / Physique), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Relevé du fournisseur, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire assistant en 3 étapes (Identité → Paiement → Livraison), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `nom` | texte |
| Agence | `agence` | texte |
| Téléphone | `telephone` | texte |
| Dette | `_d` (calculée) | money, total en pied |
| Délai | `delaiPaiement` | texte |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Identité | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| Identité | Code | `code` | text |  | Auto si vide |
| Identité | Désignation | `nom` | text | Oui |  |
| Identité | Type de personne | `type` | seg |  | Morale / Physique |
| Identité | Seuil d'endettement | `encours` | money |  |  |
| Identité | Compte comptable | `compte` | text |  |  |
| Identité | Téléphone | `telephone` | text |  |  |
| Identité | E-mail | `email` | email |  |  |
| Identité | Boîte postale | `bp` | text |  |  |
| Identité | N° contribuable | `niu` | text |  |  |
| Identité | Registre de commerce | `rccm` | text |  |  |
| Identité | Inscrit au fichier des contribuables | `inscrit` | toggle |  | Détermine le taux de précompte. |
| Identité | Adresse | `adresse` | textarea |  |  |
| Paiement | Mode de paiement | `modePaiement` | select |  | Espèces / Chèque / Virement / Versement / Mobile Money / Effet de commerce |
| Paiement | Délai de paiement | `delaiPaiement` | number (j) |  |  |
| Paiement | Devise | `devise` | select |  | XAF / USD / EUR / GBP |
| Paiement | Banque | `banque` | text |  |  |
| Paiement | N° de compte | `rib` | text |  |  |
| Livraison | Mode de livraison | `modeLivraison` | text |  |  |
| Livraison | Délai de livraison | `delaiLivraison` | number (j) |  |  |
| Livraison | Destinataire | `nomLivraison` | text |  |  |
| Livraison | Adresse de livraison | `adresseLivraison` | text |  |  |
| Livraison | Téléphone livraison | `telLivraison` | text |  |  |
| Livraison | Gestionnaires | `gestionnaires` | chips |  | Référentiel (liste dynamique) |

## Règles de gestion

- Dette = factures fournisseurs − avoirs − règlements ± opérations fournisseurs.

## Implémentation

- Model `Partner(kind=SUPPLIER, …)`.

### Modèle Django (squelette)

```python
class Fournisseur(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    type = models.CharField(max_length=40, choices=[("Morale", "Morale"), ("Physique", "Physique")])
    encours = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    compte = models.CharField(max_length=120, blank=True, null=True)
    telephone = models.CharField(max_length=120, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    bp = models.CharField(max_length=120, blank=True, null=True)
    niu = models.CharField(max_length=120, blank=True, null=True)
    rccm = models.CharField(max_length=120, blank=True, null=True)
    inscrit = models.BooleanField(default=False)
    adresse = models.TextField(blank=True)
    mode_paiement = models.CharField(max_length=40, choices=[("Espèces", "Espèces"), ("Chèque", "Chèque"), ("Virement", "Virement"), ("Versement", "Versement"), ("Mobile Money", "Mobile Money"), ("Effet de commerce", "Effet de commerce")])
    delai_paiement = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    devise = models.CharField(max_length=40, choices=[("XAF", "XAF"), ("USD", "USD"), ("EUR", "EUR"), ("GBP", "GBP")])
    banque = models.CharField(max_length=120, blank=True, null=True)
    rib = models.CharField(max_length=120, blank=True, null=True)
    mode_livraison = models.CharField(max_length=120, blank=True, null=True)
    delai_livraison = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    nom_livraison = models.CharField(max_length=120, blank=True, null=True)
    adresse_livraison = models.CharField(max_length=120, blank=True, null=True)
    tel_livraison = models.CharField(max_length=120, blank=True, null=True)
    gestionnaires = models.ManyToManyField('Allowance', blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/fournisseurs/?search=&status=&ordering=&page=
POST   /api/biz/fournisseurs/
GET    /api/biz/fournisseurs/{id}/
PATCH  /api/biz/fournisseurs/{id}/
DELETE /api/biz/fournisseurs/{id}/
POST   /api/biz/fournisseurs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/part/part-fournisseurs/` (templates) ou Next.js `app/part/part-fournisseurs/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Demandes de prix, Factures, Règlements fournisseurs
