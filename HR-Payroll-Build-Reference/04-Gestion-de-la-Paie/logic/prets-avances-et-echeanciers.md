# Prêts / Avances

> Gestion de la Paie · écran `prets-avances-et-echeanciers` · ancre de l'application : `index.html#paie-prets`

## Objectif

Gère prêts et avances : décaissement, échéancier et retenue automatique (rubrique PRET) au bulletin.

## Composition de l'écran

- Ligne de totaux en pied de tableau (Montant, Mensualité, Reste).
- Barre de progression du remboursement.
- Action Échéancier : tableau des mensualités prévues / retenues.
- Tableau : Matricule · Nom · Date · Motif · Montant · Intérêt · Mensualité · Reste · Remboursé · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / Validé / Remboursé / Rejeté), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Échéancier, Valider, Rejeter, Invalider, Solder, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Rejeter, Invalider, Solder, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.
- Encart de calcul en direct (formulaire + détail).

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Date | `date` | date |
| Motif | `motif` | texte |
| Montant | `montant` | money, total en pied |
| Intérêt | `interet` | texte |
| Mensualité | `mensualite` | money, total en pied |
| Reste | `_reste` (calculée) | money, total en pied |
| Remboursé | `_prog` (calculée) | progress |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Motif | `motif` | select |  | Acompte sur salaire / Remboursement crédit / Retenue ration / Retenue loyer |
| — | À reverser | `reverser` | toggle |  |  |
| — | Date du prêt | `date` | date | Oui |  |
| — | Montant du prêt | `montant` | money | Oui |  |
| — | Intérêt | `interet` | number (%) |  |  |
| — | Avance | `avance` | money |  |  |
| — | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire |
| — | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Nb mois | `nbMois` | select |  | 1 / 2 / 3 / 4 / 5 / 6 / 8 / 10 / 12 / 18 / 24 |
| — | Mensualité | `mensualite` | money |  | Calculée. |
| — | Mois début | `moisDebut` | select |  | Janvier / Février / Mars / Avril / Mai / Juin / Juillet / Août / Septembre / Octobre / Novembre / Décembre |
| — | Année | `anneeDebut` | select |  | 2025 / 2026 / 2027 |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | En attente | **Validé** | Le prêt sera décaissé et les mensualités retenues à partir du mois de début. | — |
| Rejeter | En attente | **Rejeté** | — | — |
| Invalider | Validé, Rejeté | **En attente** | — | — |
| Solder | Validé | **Remboursé** | Le reste dû sera considéré comme remboursé. | `settleLoan` |

## Règles de gestion

- Total dû = Montant × (1 + Intérêt %).
- Mensualité = arrondi(Total dû / Nb mois) ; la dernière échéance absorbe l'arrondi.
- Mensualité ≤ quotité cessible (1/3 du net par défaut) sinon avertissement.
- Retenue au bulletin à partir de Mois/Année début, uniquement si Validé ; Reste = Total − Σ retenues des bulletins clôturés.
- Reste = 0 ⇒ statut Remboursé automatiquement.

## Implémentation

- Model `Loan(person, reason, to_repay, date, amount, interest, advance, pay_mode, treasury, months, installment, start_period, status)` + `LoanRepayment(loan, payslip, amount)`.

### Modèle Django (squelette)

```python
class Pret(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    motif = models.CharField(max_length=40, choices=[("ACPTE", "Acompte sur salaire"), ("CREDIT", "Remboursement crédit"), ("RATION", "Retenue ration"), ("LOYER", "Retenue loyer")])
    reverser = models.BooleanField(default=False)
    date = models.DateField()
    montant = models.DecimalField(max_digits=14, decimal_places=0)
    interet = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    avance = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    nb_mois = models.CharField(max_length=40, choices=[("1", "1"), ("2", "2"), ("3", "3"), ("4", "4"), ("5", "5"), ("6", "6"), ("8", "8"), ("10", "10"), ("12", "12"), ("18", "18"), ("24", "24")])
    mensualite = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mois_debut = models.CharField(max_length=40, choices=[("Janvier", "Janvier"), ("Février", "Février"), ("Mars", "Mars"), ("Avril", "Avril"), ("Mai", "Mai"), ("Juin", "Juin"), ("Juillet", "Juillet"), ("Août", "Août"), ("Septembre", "Septembre"), ("Octobre", "Octobre"), ("Novembre", "Novembre"), ("Décembre", "Décembre")])
    annee_debut = models.CharField(max_length=40, choices=[("2025", "2025"), ("2026", "2026"), ("2027", "2027")])
    commentaires = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("Validé", "Validé"), ("Remboursé", "Remboursé"), ("Rejeté", "Rejeté")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="Validé")
    def val(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["En attente"], target="Rejeté")
    def rej(self, by, note=""):
        AuditLog.record(self, by, "Rejeter", note)

    @transition(field=status, source=["Validé", "Rejeté"], target="En attente")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)

    @transition(field=status, source=["Validé"], target="Remboursé")
    def solde(self, by, note=""):
        AuditLog.record(self, by, "Solder", note)
        services.settleLoan(self)
```

### API REST

```
GET    /api/hr/prets/?search=&status=&ordering=&page=
POST   /api/hr/prets/
GET    /api/hr/prets/{id}/
PATCH  /api/hr/prets/{id}/
DELETE /api/hr/prets/{id}/
POST   /api/hr/prets/{id}/val/        # Valider
POST   /api/hr/prets/{id}/rej/        # Rejeter
POST   /api/hr/prets/{id}/inv/        # Invalider
POST   /api/hr/prets/{id}/solde/        # Solder
POST   /api/hr/prets/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/paie/paie-prets` (ou Next.js `app/paie/paie-prets/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Salaires
- Mène vers : Salaires, Paiements
