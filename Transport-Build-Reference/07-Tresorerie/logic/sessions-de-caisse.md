# Journaux de vente

> Trésorerie · écran `sessions-de-caisse` · ancre de l'application : `index.html#tres-sessions`

## Objectif

Journaux de vente de l'existant (Nouveau, Fermer, Réouvrir).

## Composition de l'écran

- Tableau : N° session · Caisse · Ouverture · Fermeture · Fond · Théorique · Réel · Écart · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Ouverte / Fermée / Clôturée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Journal de la session, Clôturer (contrôle), Rouvrir, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Clôturer (contrôle), Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° session | `numero` | code |
| Caisse | `caisse` | texte |
| Ouverture | `ouverture` | datetime |
| Fermeture | `fermeture` | datetime |
| Fond | `fond` | money |
| Théorique | `soldeFinal` | money |
| Réel | `soldeReel` | money |
| Écart | `ecart` | gap |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) |
| — | Fond de caisse | `fond` | money |  |  |
| — | Observation | `observation` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Clôturer (contrôle) | Fermée | **Clôturée** | La session est contrôlée par le chef de caisse et devient non modifiable. | — |
| Rouvrir | Fermée, Clôturée | **Ouverte** | Motif : Motif de la réouverture | — |

## Règles de gestion

- Ouverte (caissier) → Fermée (billetage fait) → Clôturée (contrôle du chef de caisse).
- Rouvrir : droit spécifique, motif tracé, opérations Excédent/Manquant extournées.
- Délais : ouverture et clôture au-delà des délais paramétrés ⇒ alerte.

## Implémentation

- Voir CashSession.

### Modèle Django (squelette)

```python
class Session(TimeStampedModel):
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    fond = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    observation = models.TextField(blank=True)
    status = FSMField(default="Ouverte", choices=[("Ouverte", "Ouverte"), ("Fermée", "Fermée"), ("Clôturée", "Clôturée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Fermée"], target="Clôturée")
    def close(self, by, note=""):
        AuditLog.record(self, by, "Clôturer (contrôle)", note)

    @transition(field=status, source=["Fermée", "Clôturée"], target="Ouverte")
    def reopen(self, by, note=""):
        AuditLog.record(self, by, "Rouvrir", note)
```

### API REST

```
GET    /api/bus/sessions/?search=&status=&ordering=&page=
POST   /api/bus/sessions/
GET    /api/bus/sessions/{id}/
PATCH  /api/bus/sessions/{id}/
DELETE /api/bus/sessions/{id}/
POST   /api/bus/sessions/{id}/close/        # Clôturer (contrôle)
POST   /api/bus/sessions/{id}/reopen/        # Rouvrir
POST   /api/bus/sessions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/tres/tres-sessions` (ou Next.js `app/tres/tres-sessions/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage, Ma caisse, Demandes d'explication
- Mène vers : Ma caisse, Demandes d'explication
