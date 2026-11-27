# Personnel extérieur

> Gestion des RH · écran `interimaires-consultants-sous-traitants` · ancre de l'application : `index.html#rh-personnel-exterieur`

## Objectif

Personnes travaillant pour l'entreprise sans contrat de travail ; payées via Paiements (facture), pas via le bulletin.

## Composition de l'écran

- Tableau : Matricule · Nom · Début · Fin · Type · Montant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / En cours / Terminé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Démarrer, Terminer, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Démarrer, Terminer, Invalider, Supprimer.
- Formulaire assistant en 2 étapes (Contrat → Mission), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Matricule | `matricule` | code |
| Nom | `nom` | texte |
| Début | `debut` | date |
| Fin | `fin` | date |
| Type | `type` | chip |
| Montant | `montant` | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Contrat | Personne / équipe | `nom` | text | Oui |  |
| Contrat | Statut | `statut` | select |  | En attente / En cours / Terminé |
| Contrat | Date début | `debut` | date | Oui |  |
| Contrat | Date fin | `fin` | date | Oui |  |
| Contrat | Rémunération | `remuneration` | seg |  | Aucune / Périodique / Forfaitaire |
| Contrat | Montant | `montant` | money |  | Affiché selon un autre champ |
| Contrat | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire |
| Contrat | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| Contrat | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| Mission | Type | `type` | select |  | Intérimaire / Consultant / Sous-traitant / Personnel prêté / Personnel détaché |
| Mission | Qualification | `qualification` | text |  |  |
| Mission | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| Mission | Entreprise | `entreprise` | select |  | Référentiel (liste dynamique) |
| Mission | Téléphone | `telephone` | text |  |  |
| Mission | E-mail | `email` | text |  |  |
| Mission | Adresse | `adresse` | text |  |  |
| Mission | Tâches | `taches` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Démarrer | En attente | **En cours** | — | — |
| Terminer | En cours | **Terminé** | La prestation sera clôturée. | — |
| Invalider | En cours, Terminé | **En attente** | — | — |

## Règles de gestion

- Fin ≥ Début.
- Montant requis si rémunération ≠ Aucune.
- Périodique ⇒ une ligne de paiement proposée chaque mois ; Forfaitaire ⇒ une seule.

## Implémentation

- Model `ExternalStaff(person or name, status, start, end, pay_kind, amount, pay_mode, kind, qualification, branch, partner FK, tasks)`.

### Modèle Django (squelette)

```python
class Exterieur(TimeStampedModel):
    nom = models.CharField(max_length=120)
    statut = models.CharField(max_length=40, choices=[("En attente", "En attente"), ("En cours", "En cours"), ("Terminé", "Terminé")])
    debut = models.DateField()
    fin = models.DateField()
    remuneration = models.CharField(max_length=40, choices=[("Aucune", "Aucune"), ("Périodique", "Périodique"), ("Forfaitaire", "Forfaitaire")])
    montant = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    type = models.CharField(max_length=40, choices=[("Intérimaire", "Intérimaire"), ("Consultant", "Consultant"), ("Sous-traitant", "Sous-traitant"), ("Personnel prêté", "Personnel prêté"), ("Personnel détaché", "Personnel détaché")])
    qualification = models.CharField(max_length=120, blank=True, null=True)
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    entreprise = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Entreprise
    telephone = models.CharField(max_length=120, blank=True, null=True)
    email = models.CharField(max_length=120, blank=True, null=True)
    adresse = models.CharField(max_length=120, blank=True, null=True)
    taches = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("En cours", "En cours"), ("Terminé", "Terminé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="En cours")
    def start(self, by, note=""):
        AuditLog.record(self, by, "Démarrer", note)

    @transition(field=status, source=["En cours"], target="Terminé")
    def end(self, by, note=""):
        AuditLog.record(self, by, "Terminer", note)

    @transition(field=status, source=["En cours", "Terminé"], target="En attente")
    def undo(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/hr/exterieurs/?search=&status=&ordering=&page=
POST   /api/hr/exterieurs/
GET    /api/hr/exterieurs/{id}/
PATCH  /api/hr/exterieurs/{id}/
DELETE /api/hr/exterieurs/{id}/
POST   /api/hr/exterieurs/{id}/start/        # Démarrer
POST   /api/hr/exterieurs/{id}/end/        # Terminer
POST   /api/hr/exterieurs/{id}/undo/        # Invalider
POST   /api/hr/exterieurs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-personnel-exterieur` (ou Next.js `app/rh/rh-personnel-exterieur/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Partenaires
- Mène vers : Partenaires, Paiements
