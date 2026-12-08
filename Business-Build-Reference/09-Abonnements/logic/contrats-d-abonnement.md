# Contrats d'abonnement

> Abonnements · écran `contrats-d-abonnement` · ancre de l'application : `index.html#abo-contrats`

## Objectif

Contrats d'abonnement de l'existant (Suspension, Reprise, Terminer le contrat ; Articles).

## Composition de l'écran

- Tableau : N° · Client · Signature · Début · Fin · Type · Périodicité · Montant / période · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (En cours / Suspendu / Terminé), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Imprimer le contrat, Factures du contrat, Suspendre, Reprendre, Terminer le contrat, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec —.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| N° | `numero` | code |
| Client | `_t` (calculée) | texte |
| Signature | `date` | date |
| Début | `debut` | date |
| Fin | `fin` | date |
| Type | `typeContrat` | chip |
| Périodicité | `periodicite` | texte |
| Montant / période | `_m` (calculée) | money, total en pied |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Client | `tiers` | select | Oui | Référentiel (liste dynamique) |
| — | Date de signature | `date` | date | Oui |  |
| — | Début du contrat | `debut` | date | Oui |  |
| — | Fin du contrat | `fin` | date |  |  |
| — | Date de référence | `reference` | date |  |  |
| — | Type de contrat | `typeContrat` | seg |  | Prépayé / Postpayé |
| — | Périodicité | `periodicite` | select |  | Jour / Semaine / Mois / Année |
| — | Nombre de périodes | `nbPeriodes` | number |  |  |
| — | Décalage de facturation | `decalage` | number (jours) |  |  |
| — | TVA | `tva` | select |  | 0 % / 19,25 % |
| — | Précompte | `precompte` | select |  | 0 % / 1 % / 5 % |
| — | Mode de paiement | `modePaiement` | select |  | Espèces / Chèque / Virement / Versement / Mobile Money / Effet de commerce |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Suspendre | En cours | **Suspendu** | Motif : Motif de la suspension (date = aujourd'hui) | — |
| Reprendre | Suspendu | **En cours** | Motif : Motif de la reprise | — |
| Terminer le contrat | En cours, Suspendu | **Terminé** | Motif : Motif de l'arrêt | — |

## Règles de gestion

- Articles récurrents uniquement.
- Prépayé : facturé en début de période ; postpayé : en fin de période (+ décalage).
- Prorata à la première et à la dernière période si l'article le prévoit.
- Un contrat suspendu n'est pas facturé pendant la suspension.

## Implémentation

- Model `Subscription(number, partner, signed_on, start, end, reference_date, billing_type, periodicity, periods, invoice_offset_days, taxes…, status)` + lines + `SubscriptionEvent(kind=SUSPEND|RESUME|STOP, date, reason)`.

### Modèle Django (squelette)

```python
class Doc(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    tiers = models.ForeignKey(..., on_delete=models.PROTECT)  # Client
    date = models.DateField()
    debut = models.DateField()
    fin = models.DateField(blank=True, null=True)
    reference = models.DateField(blank=True, null=True)
    type_contrat = models.CharField(max_length=40, choices=[("Prépayé", "Prépayé"), ("Postpayé", "Postpayé")])
    periodicite = models.CharField(max_length=40, choices=[("Jour", "Jour"), ("Semaine", "Semaine"), ("Mois", "Mois"), ("Année", "Année")])
    nb_periodes = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    decalage = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    tva = models.CharField(max_length=40, choices=[("0", "0 %"), ("19.25", "19,25 %")])
    precompte = models.CharField(max_length=40, choices=[("0", "0 %"), ("1", "1 %"), ("5", "5 %")])
    mode_paiement = models.CharField(max_length=40, choices=[("Espèces", "Espèces"), ("Chèque", "Chèque"), ("Virement", "Virement"), ("Versement", "Versement"), ("Mobile Money", "Mobile Money"), ("Effet de commerce", "Effet de commerce")])
    status = FSMField(default="En cours", choices=[("En cours", "En cours"), ("Suspendu", "Suspendu"), ("Terminé", "Terminé")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["En cours"], target="Suspendu")
    def susp(self, by, note=""):
        AuditLog.record(self, by, "Suspendre", note)

    @transition(field=status, source=["Suspendu"], target="En cours")
    def resume(self, by, note=""):
        AuditLog.record(self, by, "Reprendre", note)

    @transition(field=status, source=["En cours", "Suspendu"], target="Terminé")
    def stop(self, by, note=""):
        AuditLog.record(self, by, "Terminer le contrat", note)
```

### API REST

```
GET    /api/biz/docs/?search=&status=&ordering=&page=
POST   /api/biz/docs/
GET    /api/biz/docs/{id}/
PATCH  /api/biz/docs/{id}/
DELETE /api/biz/docs/{id}/
POST   /api/biz/docs/{id}/susp/        # Suspendre
POST   /api/biz/docs/{id}/resume/        # Reprendre
POST   /api/biz/docs/{id}/stop/        # Terminer le contrat
POST   /api/biz/docs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/abo/abo-contrats/` (templates) ou Next.js `app/abo/abo-contrats/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Factures temporaires, Factures définitives
