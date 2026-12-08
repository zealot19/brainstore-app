# Caisses

> Trésorerie · écran `caisses` · ancre de l'application : `index.html#tres-caisses`

## Objectif

Caisses de l'existant (Billetage B10000…P25, Dépôt, Vente, Achat, Régularisation).

## Composition de l'écran

- Tableau : Code · Désignation · Agence · Billetage · Solde · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Ouverte / Fermée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Billetage, Relevé, Fermer la caisse, Ouvrir la caisse, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Fermer la caisse, Ouvrir la caisse, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Désignation | `nom` | texte |
| Agence | `agence` | texte |
| Billetage | `_b` (calculée) | money |
| Solde | `_s` (calculée) | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text |  |  |
| — | Désignation | `nom` | text | Oui |  |
| — | Compte comptable | `compte` | text |  |  |
| — | Solde minimal | `soldeMin` | money |  |  |
| — | Devise | `devise` | select |  | XAF / USD / EUR |
| — | Dépôts | `depot` | toggle |  |  |
| — | Ventes | `vente` | toggle |  |  |
| — | Achats | `achat` | toggle |  |  |
| — | Opérations diverses | `regul` | toggle |  |  |
| — | Gestionnaires | `gestionnaires` | chips |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Fermer la caisse | Ouverte | **Fermée** | — | — |
| Ouvrir la caisse | Fermée | **Ouverte** | — | — |

## Règles de gestion

- Billetage : comptage des billets et pièces ; l'écart avec le solde théorique est signalé.
- Une caisse fermée n'accepte ni vente ni règlement.

## Implémentation

- Model `Treasury(kind=CASH, …, cash_count JSONB)`.

### Modèle Django (squelette)

```python
class Caisse(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    compte = models.CharField(max_length=120, blank=True, null=True)
    solde_min = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    devise = models.CharField(max_length=40, choices=[("XAF", "XAF"), ("USD", "USD"), ("EUR", "EUR")])
    depot = models.BooleanField(default=False)
    vente = models.BooleanField(default=False)
    achat = models.BooleanField(default=False)
    regul = models.BooleanField(default=False)
    gestionnaires = models.ManyToManyField('Allowance', blank=True)
    status = FSMField(default="Ouverte", choices=[("Ouverte", "Ouverte"), ("Fermée", "Fermée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Ouverte"], target="Fermée")
    def close(self, by, note=""):
        AuditLog.record(self, by, "Fermer la caisse", note)

    @transition(field=status, source=["Fermée"], target="Ouverte")
    def open(self, by, note=""):
        AuditLog.record(self, by, "Ouvrir la caisse", note)
```

### API REST

```
GET    /api/biz/caisses/?search=&status=&ordering=&page=
POST   /api/biz/caisses/
GET    /api/biz/caisses/{id}/
PATCH  /api/biz/caisses/{id}/
DELETE /api/biz/caisses/{id}/
POST   /api/biz/caisses/{id}/close/        # Fermer la caisse
POST   /api/biz/caisses/{id}/open/        # Ouvrir la caisse
POST   /api/biz/caisses/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/tres/tres-caisses/` (templates) ou Next.js `app/tres/tres-caisses/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Point de vente, Transferts
- Mène vers : Point de vente, Règlements clients
