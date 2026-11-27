# Fidélité

> Billetterie · écran `clients-fideles` · ancre de l'application : `index.html#bil-fidelite`

## Objectif

Mode Fidélité de l'existant.

## Composition de l'écran

- Tableau : Code · Nom · Téléphone · Points · Dernier cadeau · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Offrir le cadeau, Réinitialiser les points, Historique des voyages, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Nom | `nom` | texte |
| Téléphone | `telephone` | texte |
| Points | `points` | points |
| Dernier cadeau | `dateCadeau` | date |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Nom | `nom` | text | Oui |  |
| — | Téléphone | `telephone` | text | Oui |  |
| — | Civilité | `civilite` | seg |  | Monsieur / Madame |
| — | Type de pièce | `typePiece` | select |  | CNI / Passeport / Carte de séjour / Récépissé CNI / Carte d'élève / Enfant / Certificat de perte / Aucune pièce |
| — | N° pièce | `piece` | text |  |  |
| — | Date de naissance | `naissance` | date |  |  |
| — | E-mail | `email` | email |  |  |

## Règles de gestion

- Client identifié par le téléphone (unique).
- Points = Σ points des billets payés ; au seuil « Points pour un cadeau », le cadeau est proposé ; Offrir le cadeau ⇒ points − seuil, date cadeau = aujourd'hui, billet gratuit (mode Gratuit).
- Réinitialiser : remise à zéro tracée (motif).

## Implémentation

- Model `Customer(code, name, phone unique, id_type, id_no, title, birth_date, email, points, last_gift_on)` + `LoyaltyMove(customer, ticket?, points, reason)`.

### Modèle Django (squelette)

```python
class Client(TimeStampedModel):
    nom = models.CharField(max_length=120)
    telephone = models.CharField(max_length=120)
    civilite = models.CharField(max_length=40, choices=[("Monsieur", "Monsieur"), ("Madame", "Madame")])
    type_piece = models.CharField(max_length=40, choices=[("CNI", "CNI"), ("Passeport", "Passeport"), ("Carte de séjour", "Carte de séjour"), ("Récépissé CNI", "Récépissé CNI"), ("Carte d'élève", "Carte d'élève"), ("Enfant", "Enfant"), ("Certificat de perte", "Certificat de perte"), ("Aucune pièce", "Aucune pièce")])
    piece = models.CharField(max_length=120, blank=True, null=True)
    naissance = models.DateField(blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/clients/?search=&status=&ordering=&page=
POST   /api/bus/clients/
GET    /api/bus/clients/{id}/
PATCH  /api/bus/clients/{id}/
DELETE /api/bus/clients/{id}/
POST   /api/bus/clients/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/bil/bil-fidelite` (ou Next.js `app/bil/bil-fidelite/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage
- Mène vers : Vente de billets
