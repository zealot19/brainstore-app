# Stagiaires

> Gestion des RH · écran `conventions-de-stage` · ancre de l'application : `index.html#rh-stagiaires`

## Objectif

Suivi des stagiaires académiques et de leur gratification.

## Composition de l'écran

- Tableau : Matricule · Nom et prénom · Début · Fin · École · Diplôme · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / En cours / Terminé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Attestation de stage, Démarrer le stage, Terminer le stage, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Démarrer le stage, Terminer le stage, Invalider, Supprimer.
- Formulaire assistant en 2 étapes (Convention → Académique), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Matricule | `matricule` | code |
| Nom et prénom | `nom` | texte |
| Début | `debut` | date |
| Fin | `fin` | date |
| École | `ecole` | texte |
| Diplôme | `diplome` | chip |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Convention | Nom et prénom | `nom` | text | Oui |  |
| Convention | Statut | `statut` | select |  | En attente / En cours / Terminé |
| Convention | Date début | `debut` | date | Oui |  |
| Convention | Date fin | `fin` | date | Oui |  |
| Convention | Gratification | `remuneration` | seg |  | Aucune / Périodique / Forfaitaire |
| Convention | Montant | `montant` | money |  | Affiché selon un autre champ |
| Convention | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire |
| Convention | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| Convention | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| Académique | École | `ecole` | text | Oui |  |
| Académique | Diplôme préparé | `diplome` | text |  |  |
| Académique | Filière | `filiere` | text |  |  |
| Académique | Spécialité | `specialite` | text |  |  |
| Académique | Niveau | `niveau` | text |  |  |
| Académique | Thème du stage | `theme` | text |  |  |
| Académique | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| Académique | Encadreur | `encadreur` | select |  | Référentiel (liste dynamique) |
| Académique | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Démarrer le stage | En attente | **En cours** | — | — |
| Terminer le stage | En cours | **Terminé** | — | — |
| Invalider | En cours, Terminé | **En attente** | — | — |

## Règles de gestion

- Durée max 6 mois (paramétrable).
- Attestation disponible uniquement au statut Terminé.

## Implémentation

- Model `Internship(...)`; gratification payée via Paiements (type « Rémunération du personnel extérieur » ou dédié).

### Modèle Django (squelette)

```python
class Stagiaire(TimeStampedModel):
    nom = models.CharField(max_length=120)
    statut = models.CharField(max_length=40, choices=[("En attente", "En attente"), ("En cours", "En cours"), ("Terminé", "Terminé")])
    debut = models.DateField()
    fin = models.DateField()
    remuneration = models.CharField(max_length=40, choices=[("Aucune", "Aucune"), ("Périodique", "Périodique"), ("Forfaitaire", "Forfaitaire")])
    montant = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    ecole = models.CharField(max_length=120)
    diplome = models.CharField(max_length=120, blank=True, null=True)
    filiere = models.CharField(max_length=120, blank=True, null=True)
    specialite = models.CharField(max_length=120, blank=True, null=True)
    niveau = models.CharField(max_length=120, blank=True, null=True)
    theme = models.CharField(max_length=120, blank=True, null=True)
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    encadreur = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Encadreur
    commentaires = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("En cours", "En cours"), ("Terminé", "Terminé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="En cours")
    def start(self, by, note=""):
        AuditLog.record(self, by, "Démarrer le stage", note)

    @transition(field=status, source=["En cours"], target="Terminé")
    def end(self, by, note=""):
        AuditLog.record(self, by, "Terminer le stage", note)

    @transition(field=status, source=["En cours", "Terminé"], target="En attente")
    def undo(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/hr/stagiaires/?search=&status=&ordering=&page=
POST   /api/hr/stagiaires/
GET    /api/hr/stagiaires/{id}/
PATCH  /api/hr/stagiaires/{id}/
DELETE /api/hr/stagiaires/{id}/
POST   /api/hr/stagiaires/{id}/start/        # Démarrer le stage
POST   /api/hr/stagiaires/{id}/end/        # Terminer le stage
POST   /api/hr/stagiaires/{id}/undo/        # Invalider
POST   /api/hr/stagiaires/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-stagiaires` (ou Next.js `app/rh/rh-stagiaires/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord
- Mène vers : Personnel, Paiements
