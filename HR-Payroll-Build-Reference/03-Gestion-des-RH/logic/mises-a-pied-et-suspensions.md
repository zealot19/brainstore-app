# Suspensions

> Gestion des RH · écran `mises-a-pied-et-suspensions` · ancre de l'application : `index.html#rh-suspensions`

## Objectif

Retenue de salaire disciplinaire.

## Composition de l'écran

- Tableau : Matricule · Nom · Date · Mois · Année · Nb jours · Motif · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En cours / Levée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Lever la suspension, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Lever la suspension, Invalider, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Date | `date` | date |
| Mois | `mois` | texte |
| Année | `annee` | texte |
| Nb jours | `jours` | num |
| Motif | `motif` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | Date de suspension | `date` | date | Oui |  |
| — | Mois de paie | `mois` | select |  | Janvier / Février / Mars / Avril / Mai / Juin / Juillet / Août / Septembre / Octobre / Novembre / Décembre |
| — | Année | `annee` | select |  | 2025 / 2026 / 2027 |
| — | Nb jours | `jours` | number | Oui |  |
| — | Motif | `motif` | text | Oui |  |
| — | Plus de détails | `details` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Lever la suspension | En cours | **Levée** | — | — |
| Invalider | Levée | **En cours** | — | — |

## Règles de gestion

- Retenue au bulletin du mois/année = salaire de base / 30 × Nb jours.
- Mise à pied disciplinaire ≤ 8 jours (Code du travail, art. 30 / convention) — avertissement au-delà.

## Implémentation

- Model `Suspension(person, date, pay_month, days, reason, details, status)`.

### Modèle Django (squelette)

```python
class Suspension(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    date = models.DateField()
    mois = models.CharField(max_length=40, choices=[("Janvier", "Janvier"), ("Février", "Février"), ("Mars", "Mars"), ("Avril", "Avril"), ("Mai", "Mai"), ("Juin", "Juin"), ("Juillet", "Juillet"), ("Août", "Août"), ("Septembre", "Septembre"), ("Octobre", "Octobre"), ("Novembre", "Novembre"), ("Décembre", "Décembre")])
    annee = models.CharField(max_length=40, choices=[("2025", "2025"), ("2026", "2026"), ("2027", "2027")])
    jours = models.DecimalField(max_digits=10, decimal_places=2)
    motif = models.CharField(max_length=120)
    details = models.TextField(blank=True)
    status = FSMField(default="En cours", choices=[("En cours", "En cours"), ("Levée", "Levée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En cours"], target="Levée")
    def lever(self, by, note=""):
        AuditLog.record(self, by, "Lever la suspension", note)

    @transition(field=status, source=["Levée"], target="En cours")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/hr/suspensions/?search=&status=&ordering=&page=
POST   /api/hr/suspensions/
GET    /api/hr/suspensions/{id}/
PATCH  /api/hr/suspensions/{id}/
DELETE /api/hr/suspensions/{id}/
POST   /api/hr/suspensions/{id}/lever/        # Lever la suspension
POST   /api/hr/suspensions/{id}/inv/        # Invalider
POST   /api/hr/suspensions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-suspensions` (ou Next.js `app/rh/rh-suspensions/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Salaires
