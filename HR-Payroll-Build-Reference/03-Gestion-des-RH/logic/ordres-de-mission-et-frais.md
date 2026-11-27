# Missions

> Gestion des RH · écran `ordres-de-mission-et-frais` · ancre de l'application : `index.html#rh-missions`

## Objectif

Ordres de mission et prise en charge des frais.

## Composition de l'écran

- Tableau : N° d'ordre · Matricule · Nom · Début · Fin · Lieu · Frais · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Brouillon / Validée / Payée / Annulée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer l'ordre de mission, Valider, Invalider, Payer les frais, Annuler, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Valider, Invalider, Payer les frais, Annuler, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° d'ordre | `ordre` | code |
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Début | `debut` | date |
| Fin | `fin` | date |
| Lieu | `lieu` | texte |
| Frais | `frais` | money |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Personne | `matricule` | select | Oui | Référentiel (liste dynamique) |
| — | N° d'ordre | `ordre` | text |  | Auto si vide. |
| — | Date début | `debut` | date | Oui |  |
| — | Date fin | `fin` | date | Oui |  |
| — | Frais de mission | `frais` | money |  |  |
| — | Mode de paiement | `mode` | select |  | Paiement espèce / Virement bancaire / Chèque bancaire / Élément de salaire |
| — | Banque | `banque` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Caisse | `caisse` | select |  | Référentiel (liste dynamique) · Affiché selon un autre champ |
| — | Mois de paie | `mois` | select |  | Janvier / Février / Mars / Avril / Mai / Juin / Juillet / Août / Septembre / Octobre / Novembre / Décembre · Affiché selon un autre champ |
| — | Année | `annee` | select |  | 2025 / 2026 / 2027 · Affiché selon un autre champ |
| — | Mode de transport | `transport` | text |  |  |
| — | Lieu de mission | `lieu` | text | Oui |  |
| — | Motif | `motif` | text | Oui |  |
| — | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Valider | Brouillon | **Validée** | — | — |
| Invalider | Validée | **Brouillon** | — | — |
| Payer les frais | Validée | **Payée** | Un paiement « Frais de mission » sera généré. | `payMission` |
| Annuler | Brouillon | **Annulée** | — | — |

## Règles de gestion

- N° d'ordre auto : OM-AAAA-NNN.
- Pas deux missions qui se chevauchent pour la même personne.
- Mode Élément de salaire ⇒ rubrique MISSION (non imposable) au bulletin du mois choisi ; sinon Paiement en caisse/banque.

## Implémentation

- Model `Mission(person, order_no, start, end, fees, pay_mode, treasury, pay_month, transport, place, reason, status)`.

### Modèle Django (squelette)

```python
class Mission(TimeStampedModel):
    matricule = models.ForeignKey(..., on_delete=models.PROTECT)  # Personne
    ordre = models.CharField(max_length=120, blank=True, null=True)
    debut = models.DateField()
    fin = models.DateField()
    frais = models.DecimalField(max_digits=14, decimal_places=0, blank=True, null=True)
    mode = models.CharField(max_length=40, choices=[("Paiement espèce", "Paiement espèce"), ("Virement bancaire", "Virement bancaire"), ("Chèque bancaire", "Chèque bancaire"), ("Élément de salaire", "Élément de salaire")])
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    caisse = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Caisse
    mois = models.CharField(max_length=40, choices=[("Janvier", "Janvier"), ("Février", "Février"), ("Mars", "Mars"), ("Avril", "Avril"), ("Mai", "Mai"), ("Juin", "Juin"), ("Juillet", "Juillet"), ("Août", "Août"), ("Septembre", "Septembre"), ("Octobre", "Octobre"), ("Novembre", "Novembre"), ("Décembre", "Décembre")])
    annee = models.CharField(max_length=40, choices=[("2025", "2025"), ("2026", "2026"), ("2027", "2027")])
    transport = models.CharField(max_length=120, blank=True, null=True)
    lieu = models.CharField(max_length=120)
    motif = models.CharField(max_length=120)
    commentaires = models.TextField(blank=True)
    status = FSMField(default="Brouillon", choices=[("Brouillon", "Brouillon"), ("Validée", "Validée"), ("Payée", "Payée"), ("Annulée", "Annulée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Brouillon"], target="Validée")
    def val(self, by, note=""):
        AuditLog.record(self, by, "Valider", note)

    @transition(field=status, source=["Validée"], target="Brouillon")
    def inv(self, by, note=""):
        AuditLog.record(self, by, "Invalider", note)

    @transition(field=status, source=["Validée"], target="Payée")
    def pay(self, by, note=""):
        AuditLog.record(self, by, "Payer les frais", note)
        services.payMission(self)

    @transition(field=status, source=["Brouillon"], target="Annulée")
    def cancel(self, by, note=""):
        AuditLog.record(self, by, "Annuler", note)
```

### API REST

```
GET    /api/hr/missions/?search=&status=&ordering=&page=
POST   /api/hr/missions/
GET    /api/hr/missions/{id}/
PATCH  /api/hr/missions/{id}/
DELETE /api/hr/missions/{id}/
POST   /api/hr/missions/{id}/val/        # Valider
POST   /api/hr/missions/{id}/inv/        # Invalider
POST   /api/hr/missions/{id}/pay/        # Payer les frais
POST   /api/hr/missions/{id}/cancel/        # Annuler
POST   /api/hr/missions/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-missions` (ou Next.js `app/rh/rh-missions/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Fiche de présence
- Mène vers : Paiements, Fiche des dépenses
