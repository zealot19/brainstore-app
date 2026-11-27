# Demandes d'explication

> Trésorerie · écran `demandes-d-explication` · ancre de l'application : `index.html#tres-demandes`

## Objectif

Traitement des écarts de caisse.

## Composition de l'écran

- Tableau : N° demande · Session · Caisse · Date · Objet · Délai · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En attente / Répondue / Classée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Enregistrer la réponse, Classer, Invalider, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Classer, Invalider, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° demande | `numero` | code |
| Session | `session` | code |
| Caisse | `caisse` | texte |
| Date | `date` | date |
| Objet | `objet` | texte |
| Délai | `delai` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) |
| — | Date de la demande | `date` | date |  |  |
| — | Délai de réponse | `delai` | number (h) |  |  |
| — | Objet | `objet` | text | Oui |  |
| — | Contenu de la demande | `contenu` | textarea |  |  |
| — | Réponse du caissier | `reponse` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Enregistrer la réponse | En attente | **Répondue** | Motif : Réponse du caissier | — |
| Classer | Répondue | **Classée** | — | — |
| Invalider | Répondue, Classée | **En attente** | — | — |

## Règles de gestion

- Créée automatiquement à la fermeture d'une session avec écart hors tolérance (objet paramétré).
- Délai dépassé sans réponse ⇒ alerte au chef de caisse ; au-delà du maximum de demandes en attente, la caisse ne peut plus être ouverte.

## Implémentation

- Model `ExplanationRequest(number, cash_session, cash_desk, requested_on, due_hours, subject, body, answer, answered_on, status)`.

### Modèle Django (squelette)

```python
class Demande(TimeStampedModel):
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    date = models.DateField(blank=True, null=True)
    delai = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    objet = models.CharField(max_length=120)
    contenu = models.TextField(blank=True)
    reponse = models.TextField(blank=True)
    status = FSMField(default="En attente", choices=[("En attente", "En attente"), ("Répondue", "Répondue"), ("Classée", "Classée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En attente"], target="Répondue")
    def answer(self, by, note=""):
        AuditLog.record(self, by, "Enregistrer la réponse", note)

    @transition(field=status, source=["Répondue"], target="Classée")
    def file(self, by, note=""):
        AuditLog.record(self, by, "Classer", note)

    @transition(field=status, source=["Répondue", "Classée"], target="En attente")
    def reopen(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)
```

### API REST

```
GET    /api/bus/demandes/?search=&status=&ordering=&page=
POST   /api/bus/demandes/
GET    /api/bus/demandes/{id}/
PATCH  /api/bus/demandes/{id}/
DELETE /api/bus/demandes/{id}/
POST   /api/bus/demandes/{id}/answer/        # Enregistrer la réponse
POST   /api/bus/demandes/{id}/file/        # Classer
POST   /api/bus/demandes/{id}/reopen/        # Invalider
POST   /api/bus/demandes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/tres/tres-demandes` (ou Next.js `app/tres/tres-demandes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Ma caisse, Journaux de vente
- Mène vers : Journaux de vente
