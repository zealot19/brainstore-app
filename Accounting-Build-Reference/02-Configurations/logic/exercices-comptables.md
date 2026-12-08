# Exercices

> Configurations · écran `exercices-comptables` · ancre de l'application : `index.html#conf-exercices`

## Objectif

Gestion des exercices (Clôturer, Modifier, Annuler, Détail de l'existant) et choix de l'exercice courant.

## Composition de l'écran

- Clôturer ouvre un assistant : contrôles (écritures en brouillon, écritures déséquilibrées, comptes d'attente 47 non soldés), calcul du résultat, écriture de détermination du résultat (journal CLO), création de l'exercice suivant et des à-nouveaux (journal AN).
- Tableau : Exercice · Début · Fin · Régime · Progression · Courant · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En cours / Clôturé / Annulé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Définir comme exercice courant, Clôturer l'exercice, Rouvrir, Annuler l'exercice, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Clôturer l'exercice.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Exercice | `annee` | code |
| Début | `debut` | date |
| Fin | `fin` | date |
| Régime | `regime` | chip |
| Progression | `_p` (calculée) | progress |
| Courant | `_c` (calculée) | bool |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Année | `annee` | number | Oui |  |
| — | Date de début | `debut` | date | Oui |  |
| — | Date de fin | `fin` | date | Oui |  |
| — | Régime d'imposition | `regime` | seg |  | Réel / Simplifié |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Clôturer l'exercice | En cours | **Clôturé** | — | `closeExercise` |
| Rouvrir | Clôturé | **En cours** | Motif : Motif de la réouverture | `reopenExercise` |
| Annuler l'exercice | En cours | **Annulé** | Motif : Motif | — |

## Règles de gestion

- Un exercice dure 12 mois en principe (de 6 à 24 mois à la création ou à la cessation, SYSCOHADA) ; pas de chevauchement.
- Clôture impossible s'il reste des écritures en brouillon ou déséquilibrées.
- Après clôture, aucune écriture ne peut être créée, modifiée ou invalidée sur l'exercice.
- Rouvrir : droit spécifique, supprime les à-nouveaux générés si l'exercice suivant n'a pas encore d'écriture validée.
- Annuler : seulement sans écriture.

## Implémentation

- Model `FiscalYear(year, start, end, tax_regime, status, closed_at, closed_by)`.
- POST /api/acc/fiscal-years/{id}/close/ (transaction, verrou).

### Modèle Django (squelette)

```python
class Exercice(TimeStampedModel):
    annee = models.DecimalField(max_digits=10, decimal_places=2)
    debut = models.DateField()
    fin = models.DateField()
    regime = models.CharField(max_length=40, choices=[("Réel", "Réel"), ("Simplifié", "Simplifié")])
    status = FSMField(default="En cours", choices=[("En cours", "En cours"), ("Clôturé", "Clôturé"), ("Annulé", "Annulé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En cours"], target="Clôturé")
    def close(self, by, note=""):
        AuditLog.record(self, by, "Clôturer l'exercice", note)
        services.closeExercise(self)

    @transition(field=status, source=["Clôturé"], target="En cours")
    def reopen(self, by, note=""):
        AuditLog.record(self, by, "Rouvrir", note)
        services.reopenExercise(self)

    @transition(field=status, source=["En cours"], target="Annulé")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler l'exercice", note)
```

### API REST

```
GET    /api/acc/exercices/?search=&status=&ordering=&page=
POST   /api/acc/exercices/
GET    /api/acc/exercices/{id}/
PATCH  /api/acc/exercices/{id}/
DELETE /api/acc/exercices/{id}/
POST   /api/acc/exercices/{id}/close/        # Clôturer l'exercice
POST   /api/acc/exercices/{id}/reopen/        # Rouvrir
POST   /api/acc/exercices/{id}/cancel/        # Annuler l'exercice
POST   /api/acc/exercices/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/conf/conf-exercices/` (templates) ou Next.js `app/conf/conf-exercices/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage
- Mène vers : Paramétrage, Bilan
