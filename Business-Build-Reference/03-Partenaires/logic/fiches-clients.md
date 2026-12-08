# Clients

> Partenaires · écran `fiches-clients` · ancre de l'application : `index.html#part-clients`

## Objectif

Fiches clients (Corbeille, Modifier, Gestionnaires, Détail de l'existant).

## Composition de l'écran

- Tableau : Code · Désignation · Agence · Téléphone · Créance · Seuil · Utilisation · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Morale / Physique), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Relevé du client, Nouvelle facture, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire assistant en 3 étapes (Identité → Paiement → Livraison), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `nom` | texte |
| Agence | `agence` | texte |
| Téléphone | `telephone` | texte |
| Créance | `_c` (calculée) | money, total en pied |
| Seuil | `_e` (calculée) | money |
| Utilisation | `_u` (calculée) | progress |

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
| Identité | Commercial | `commercial` | select |  | Référentiel (liste dynamique) |

## Règles de gestion

- Code unique (format du Paramétrage si génération automatique).
- Créance = factures DOIT − avoirs − règlements ± opérations clients.
- Seuil d'endettement : une nouvelle facture ou commande qui fait dépasser le seuil est bloquée (sauf paramètre).
- Précompte 1 % si inscrit, 5 % sinon (paramètres).

## Implémentation

- Model `Partner(kind=CLIENT, code, name, person_type, credit_limit, gl_account, currency, payment_mode, payment_days, delivery…)` + M2M managers.

### Modèle Django (squelette)

```python
class Client(TimeStampedModel):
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
    commercial = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Commercial
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/clients/?search=&status=&ordering=&page=
POST   /api/biz/clients/
GET    /api/biz/clients/{id}/
PATCH  /api/biz/clients/{id}/
DELETE /api/biz/clients/{id}/
POST   /api/biz/clients/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/part/part-clients/` (templates) ou Next.js `app/part/part-clients/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Commerciaux
- Mène vers : Devis, Factures, Règlements clients, Partenaires
