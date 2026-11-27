# Paiements

> Gestion de la Paie · écran `decaissements-et-reglements` · ancre de l'application : `index.html#paie-paiements`

## Objectif

Toutes les sorties d'argent liées au personnel, avec double contrôle (saisie / validation).

## Composition de l'écran

- « Générer depuis la paie » : crée un paiement par trésorerie à partir des bulletins Validés/Clôturés non réglés de la période (équivalent de « Lancer la simulation » de l'existant).
- Actions : Nouveau, Valider, Invalider, Annuler, Supprimer (brouillon), Pièce de caisse.
- Tableau : Date · Mode · N° pièce · Trésorerie · Type de dépense · Bénéficiaire · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Brouillon / Validé / Annulé), Recharger, Nouveau, Générer depuis la paie.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Pièce de caisse / ordre de virement, Valider, Invalider, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Invalider, Annuler, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Date | `date` | date |
| Mode | `mode` | texte |
| N° pièce | `piece` | code |
| Trésorerie | `tresor` | texte |
| Type de dépense | `typeDepense` | texte |
| Bénéficiaire | `_benef` (calculée) | texte |
| Montant | `montant` | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type de dépense | `typeDepense` | select | Oui | Référentiel (liste dynamique) |
| — | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire |
| — | Trésorerie | `tresor` | select | Oui | Référentiel (liste dynamique) |
| — | Bénéficiaire | `beneficiaire` | seg |  | Personnel / Partenaire |
| — | Personnel | `personnel` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Partenaire | `partenaire` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | N° pièce | `piece` | text |  |  |
| — | Date de paiement | `date` | date | Oui |  |
| — | Montant | `montant` | money | Oui |  |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Brouillon | **Validé** | Le paiement sera comptabilisé en trésorerie. | — |
| Invalider | Validé | **Brouillon** | — | — |
| Annuler | Brouillon | **Annulé** | — | — |

## Règles de gestion

- Validé ⇒ marque les bulletins concernés « Réglé » et génère l'écriture 42 / 52-57 dans G-Accounting.
- Invalider ⇒ extourne l'écriture et repasse les bulletins en « Non réglé ».
- Seuls les Brouillons sont supprimables.
- Montant > 0 ; solde de caisse suffisant (avertissement).

## Implémentation

- Model `Payment(expense_type FK, pay_mode, treasury FK, beneficiary_kind, person FK null, partner FK null, ref, date, amount, comments, status)` + `PaymentPayslip(payment, payslip)`.

### Modèle Django (squelette)

```python
class Paiement(TimeStampedModel):
    type_depense = models.ForeignKey(..., on_delete=models.PROTECT)  # Type de dépense
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire")])
    tresor = models.ForeignKey(..., on_delete=models.PROTECT)  # Trésorerie
    beneficiaire = models.CharField(max_length=40, choices=[("Personnel", "Personnel"), ("Partenaire", "Partenaire")])
    personnel = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Personnel
    partenaire = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Partenaire
    piece = models.CharField(max_length=120, blank=True, null=True)
    date = models.DateField()
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    commentaires = models.TextField(blank=True)
    status = FSMField(default="Brouillon", choices=[("Brouillon", "Brouillon"), ("Validé", "Validé"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Brouillon"], target="Validé")
    def val(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["Validé"], target="Brouillon")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)

    @transition(field=status, source=["Brouillon"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
```

### API REST

```
GET    /api/hr/paiements/?search=&status=&ordering=&page=
POST   /api/hr/paiements/
GET    /api/hr/paiements/{id}/
PATCH  /api/hr/paiements/{id}/
DELETE /api/hr/paiements/{id}/
POST   /api/hr/paiements/{id}/val/        # Valider
POST   /api/hr/paiements/{id}/inv/        # Invalider
POST   /api/hr/paiements/{id}/cancel/        # Annuler
POST   /api/hr/paiements/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/paie/paie-paiements` (ou Next.js `app/paie/paie-paiements/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Trésorerie, Partenaires, Types de dépense, Personnel extérieur, Stagiaires, Congés, Missions, Formations, Prêts / Avances, Salaires, Fiche des dépenses
- Mène vers : Salaires, Trésorerie, Fiche des dépenses
