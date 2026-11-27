# Historique SMS

> Communication · écran `historique-et-campagnes` · ancre de l'application : `index.html#com-historique`

## Objectif

Historique SMS et Campagnes SMS de l'existant.

## Composition de l'écran

- Tableau : Date · Destinataire · Téléphone · Message · SMS · Auto · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Envoyé / En file / Échec), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Renvoyer, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Renvoyer, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Date | `date` | datetime |
| Destinataire | `nom` | texte |
| Téléphone | `telephone` | texte |
| Message | `message` | texte |
| SMS | `sms` | num |
| Auto | `auto` | bool |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Message | `message` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Renvoyer | Échec | **En file** | — | — |

## Règles de gestion

- Statut mis à jour par l'accusé de réception de l'agrégateur (webhook).
- Campagne : total, envoyés, erreurs, coefficient (SMS par message).

## Implémentation

- Models `SmsMessage(campaign?, to, name, body, segments, auto_event?, status, provider_id, sent_at)` + `SmsCampaign(list, name, sender, started_at, finished_at, total, sent, failed, coef, status)`.

### Modèle Django (squelette)

```python
class SmsHistorique(TimeStampedModel):
    message = models.TextField(blank=True)
    status = FSMField(default="Envoyé", choices=[("Envoyé", "Envoyé"), ("En file", "En file"), ("Échec", "Échec")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Échec"], target="En file")
    def retry(self, by, note=""):
        AuditLog.record(self, by, "Renvoyer", note)
```

### API REST

```
GET    /api/bus/smsHistorique/?search=&status=&ordering=&page=
POST   /api/bus/smsHistorique/
GET    /api/bus/smsHistorique/{id}/
PATCH  /api/bus/smsHistorique/{id}/
DELETE /api/bus/smsHistorique/{id}/
POST   /api/bus/smsHistorique/{id}/retry/        # Renvoyer
POST   /api/bus/smsHistorique/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/com/com-historique` (ou Next.js `app/com/com-historique/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Envoi de SMS
- Mène vers : Envoi de SMS
