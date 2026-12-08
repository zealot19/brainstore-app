# Factures temporaires

> Abonnements · écran `factures-temporaires` · ancre de l'application : `index.html#abo-temporaires`

## Objectif

Factures temporaires de l'existant (Générer).

## Composition de l'écran

- Générer : période (mois, année), contrats (tous ou un client) → aperçu → création des factures temporaires.
- Tableau : N° · Contrat · Client · Date · Période du · au · Montant TTC · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (À valider / Définitive), Recharger, Nouveau, Générer.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Rendre définitive, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Rendre définitive, Supprimer.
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
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Date de facture | `date` | date | Oui |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Rendre définitive | À valider | **Définitive** | — | `finalize` |

## Règles de gestion

- Une seule facture par contrat et par période (idempotent).
- Rendre définitive : numéro de facture DOIT attribué, créance du client, la facture rejoint Ventes › Factures.

## Implémentation

- POST /api/biz/subscriptions/generate {period} ; POST /api/biz/subscription-invoices/{id}/finalize.

### Modèle Django (squelette)

```python
class Doc(TimeStampedModel):
    date = models.DateField()
    status = FSMField(default="À valider", choices=[("À valider", "À valider"), ("Définitive", "Définitive")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["À valider"], target="Définitive")
    def final(self, by, note=""):
        AuditLog.record(self, by, "Rendre définitive", note)
        services.finalize(self)
```

### API REST

```
GET    /api/biz/docs/?search=&status=&ordering=&page=
POST   /api/biz/docs/
GET    /api/biz/docs/{id}/
PATCH  /api/biz/docs/{id}/
DELETE /api/biz/docs/{id}/
POST   /api/biz/docs/{id}/final/        # Rendre définitive
POST   /api/biz/docs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/abo/abo-temporaires/` (templates) ou Next.js `app/abo/abo-temporaires/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Contrats d'abonnement
- Mène vers : Factures définitives
