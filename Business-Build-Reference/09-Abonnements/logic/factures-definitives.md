# Factures définitives

> Abonnements · écran `factures-definitives` · ancre de l'application : `index.html#abo-definitives`

## Objectif

Factures définitives de l'existant (abonnements).

## Composition de l'écran

- Tableau : N° · Contrat · Client · Date · Période du · au · Montant TTC · Reste · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Non réglée / Partiellement réglée / Réglée / Annulée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer, Enregistrer un règlement, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° | `numero` | code |
| Contrat | `contrat` | code |
| Client | `_t` (calculée) | texte |
| Date | `date` | date |
| Période du | `debut` | date |
| au | `fin` | date |
| Montant TTC | `_m` (calculée) | money, total en pied |
| Reste | `_r` (calculée) | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Date | `date` | date | Oui |  |

## Règles de gestion

- Mêmes règles que les factures de vente.

## Implémentation

- Vue des `CommercialDocument(kind=INVOICE, subscription≠null)`.

### Modèle Django (squelette)

```python
class Doc(TimeStampedModel):
    date = models.DateField()
    status = FSMField(default="Non réglée", choices=[("Non réglée", "Non réglée"), ("Partiellement réglée", "Partiellement réglée"), ("Réglée", "Réglée"), ("Annulée", "Annulée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/biz/docs/?search=&status=&ordering=&page=
POST   /api/biz/docs/
GET    /api/biz/docs/{id}/
PATCH  /api/biz/docs/{id}/
DELETE /api/biz/docs/{id}/
POST   /api/biz/docs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/abo/abo-definitives/` (templates) ou Next.js `app/abo/abo-definitives/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Contrats d'abonnement, Factures temporaires
- Mène vers : Règlements clients
