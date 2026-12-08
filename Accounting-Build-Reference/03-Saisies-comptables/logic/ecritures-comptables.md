# Opérations

> Saisies comptables · écran `ecritures-comptables` · ancre de l'application : `index.html#saisie-operations`

## Objectif

Gestion des opérations de l'existant : liste + formulaire de saisie (Agence, Journal, Modèle, Date, Libellé, Détail) et lignes (Compte, Libellé, Débit, Crédit).

## Composition de l'écran

- Éditeur d'écriture plein écran : en-tête, grille des lignes avec autocomplétion des comptes finaux (numéro ou intitulé), totaux débit / crédit et écart en direct, bouton « Équilibrer », ordre des lignes (▲▼).
- Raccourcis : Alt+A ajouter une ligne, Alt+E équilibrer, Alt+S enregistrer en brouillon, Alt+V enregistrer et valider (Alt+N / Alt+M / Alt+V / Alt+R dans l'existant).
- Choisir un modèle crée ses lignes ; « Équilibre débit/crédit » se calcule seul.
- Liste : Valider / Invalider en masse, filtre Brouillon / Validée, colonne Équilibre (✓ ou écart), total des montants.
- Recherche avancée de l'existant (période, compte, modèle, transaction, journal, agence, automatique, statut) = recherche + filtres de la liste.
- Tableau : Numéro · Date · Journal · Libellé · Agence · Modèle · Transaction · Pièces · Montant · Équilibre · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Brouillon / Validée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Visualiser l'écriture, Contre-passer, Envoyer des pièces jointes, Valider, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Numéro | `numero` | code |
| Date | `date` | date |
| Journal | `journal` | code |
| Libellé | `libelle` | texte |
| Agence | `agence` | texte |
| Modèle | `modele` | texte |
| Transaction | `transaction` | texte |
| Pièces | `_pj` (calculée) | num |
| Montant | `_m` (calculée) | money, total en pied |
| Équilibre | `_eq` (calculée) | eq |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Journal | `journal` | select |  | Référentiel (liste dynamique) |
| — | Date | `date` | date | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Modèle | `modele` | text |  |  |
| — | Détail | `detail` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Brouillon | **Validée** | — | `validateEntry` |
| Invalider | Validée | **Brouillon** | Motif : Motif de l'invalidation | — |

## Règles de gestion

- Au moins deux lignes ; chaque ligne a un débit ou un crédit (pas les deux, pas zéro).
- Comptes finaux, ouverts et existants ; journal ouvert ; date dans un exercice « En cours ».
- Valider : débit = crédit (au franc près), pièce jointe si exigée par le paramétrage ou le modèle.
- Une écriture validée n'est plus modifiable : on l'invalide (motif, exercice ouvert) ou on la contre-passe (écriture inverse datée du jour).
- N° d'opération : format du Paramétrage (00377/2026), attribué à la création ; n° de pièce du journal attribué à la validation.

## Implémentation

- Models `JournalEntry(number, journal_number, date, journal, branch, template?, transaction?, label, detail, status, validated_at/by, reversal_of?)` + `JournalEntryLine(entry, position, account, label, debit, credit)`.
- CHECK (debit >= 0 AND credit >= 0 AND (debit = 0) <> (credit = 0)).
- Validation = transaction SQL avec contrôle d'équilibre côté serveur.

### Modèle Django (squelette)

```python
class Operation(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    journal = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Journal
    date = models.DateField()
    libelle = models.CharField(max_length=120)
    modele = models.CharField(max_length=120, blank=True, null=True)
    detail = models.TextField(blank=True)
    status = FSMField(default="Brouillon", choices=[("Brouillon", "Brouillon"), ("Validée", "Validée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Brouillon"], target="Validée")
    def validate(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)
        services.validateEntry(self)

    @transition(field=status, source=["Validée"], target="Brouillon")
    def invalidate(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/acc/operations/?search=&status=&ordering=&page=
POST   /api/acc/operations/
GET    /api/acc/operations/{id}/
PATCH  /api/acc/operations/{id}/
DELETE /api/acc/operations/{id}/
POST   /api/acc/operations/{id}/validate/        # Valider
POST   /api/acc/operations/{id}/invalidate/        # Invalider
POST   /api/acc/operations/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/saisie/saisie-operations/` (templates) ou Next.js `app/saisie/saisie-operations/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Paramétrage, Plan comptable, Modèles de saisie, Journaux comptables, Transactions, Relevé de compte, Journal, Grand livre, Balance, Bilan, Compte de résultat
- Mène vers : Modèles de saisie, Journaux comptables, Journal, Grand livre
