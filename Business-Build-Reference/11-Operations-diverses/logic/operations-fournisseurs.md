# Opérations fournisseurs

> Opérations diverses · écran `operations-fournisseurs` · ancre de l'application : `index.html#od-fournisseurs`

## Objectif

Opérations fournisseurs de l'existant (Nouveau, Rechercher, Archives ; Déverrouiller, Invalider, Détail, Joindre un document, Utiliser une pièce jointe).

## Composition de l'écran

- Tableau : Pièce · Date · Fournisseur · Contrepartie · Libellé · Agence · Montant · PJ · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Brouillon / Validée / Invalidée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Joindre un document, Valider, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Pièce | `piece` | code |
| Date | `date` | date |
| Fournisseur | `_t` (calculée) | texte |
| Contrepartie | `contrepartie` | texte |
| Libellé | `libelle` | texte |
| Agence | `agence` | texte |
| Montant | `montant` | money, total en pied |
| PJ | `_pj` (calculée) | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | N° pièce | `piece` | text |  | Auto si vide |
| — | Date | `date` | date | Oui |  |
| — | Fournisseur | `tiers` | select | Oui | Référentiel (liste dynamique) |
| — | Contrepartie | `contrepartie` | select |  | Référentiel (liste dynamique) |
| — | Sens | `sensOp` | seg |  | Crédit (augmente la dette) / Débit (diminue la dette) |
| — | Libellé | `libelle` | text | Oui |  |
| — | Montant | `montant` | money | Oui |  |
| — | TVA | `tva` | select |  | 0 % / 19,25 % |
| — | Devise | `devise` | select |  | XAF / USD / EUR |
| — | Détail | `detail` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Brouillon | **Validée** | — | — |
| Invalider | Validée | **Invalidée** | Motif : Motif de l'invalidation | — |

## Règles de gestion

- N° de pièce selon le Paramétrage (EXP-, INC-, TRF-, REG-, RGF-).
- Valider : mouvement de trésorerie (et du compte de tiers pour les opérations clients / fournisseurs) ; une sortie sous le solde minimal est refusée.
- Invalider : contre-mouvement, jamais de suppression d'une opération validée.
- Devise étrangère : montant converti au taux de change saisi.
- Nature : liste de « Configuration des opérations ».

## Implémentation

- Model `CashOperation(kind=FSSEUR, number, date, branch, treasury, counterpart, partner?, label, amount, vat_rate, currency, fx_rate, detail, status)`.

### Modèle Django (squelette)

```python
class Regul(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    piece = models.CharField(max_length=120, blank=True, null=True)
    date = models.DateField()
    tiers = models.ForeignKey(..., on_delete=models.PROTECT)  # Fournisseur
    contrepartie = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Contrepartie
    sens_op = models.CharField(max_length=40, choices=[("Crédit (augmente la dette)", "Crédit (augmente la dette)"), ("Débit (diminue la dette)", "Débit (diminue la dette)")])
    libelle = models.CharField(max_length=120)
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    tva = models.CharField(max_length=40, choices=[("0", "0 %"), ("19.25", "19,25 %")])
    devise = models.CharField(max_length=40, choices=[("XAF", "XAF"), ("USD", "USD"), ("EUR", "EUR")])
    detail = models.TextField(blank=True)
    status = FSMField(default="Brouillon", choices=[("Brouillon", "Brouillon"), ("Validée", "Validée"), ("Invalidée", "Invalidée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Brouillon"], target="Validée")
    def validate(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["Validée"], target="Invalidée")
    def invalidate(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/biz/regul/?search=&status=&ordering=&page=
POST   /api/biz/regul/
GET    /api/biz/regul/{id}/
PATCH  /api/biz/regul/{id}/
DELETE /api/biz/regul/{id}/
POST   /api/biz/regul/{id}/validate/        # Valider
POST   /api/biz/regul/{id}/invalidate/        # Invalider
POST   /api/biz/regul/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/od/od-fournisseurs/` (templates) ou Next.js `app/od/od-fournisseurs/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Configuration des opérations, Opérations diverses
