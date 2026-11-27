# SMS prédéfinis

> Communication · écran `modeles-de-sms` · ancre de l'application : `index.html#com-predefinis`

## Objectif

Modèles et SMS automatiques par événement.

## Composition de l'écran

- Tableau : Code · Libellé · Déclencheur · Message · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Déclencheur | `auto` | texte |
| Message | `message` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Statut | `statut` | seg |  | Actif / Inactif |
| — | SMS automatique | `auto` | select |  | Désactivé / Nouvelle réservation / Nouveau bagage / Nouveau colis / Colis reçu / Retard voyage / Annulation voyage |
| — | Message | `message` | textarea | Oui | Variables : {client} {ticket} {destination} {date} {heure} {siege} {voyage} {destinataire} {agence} {minutes} |

## Règles de gestion

- Un seul modèle actif par déclencheur.
- Variables inconnues refusées à l'enregistrement.

## Implémentation

- Model `SmsTemplate(code, label, active, auto_event, body)`.

### Modèle Django (squelette)

```python
class SmsPredefini(TimeStampedModel):
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    statut = models.CharField(max_length=40, choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    auto = models.CharField(max_length=40, choices=[("Désactivé", "Désactivé"), ("Nouvelle réservation", "Nouvelle réservation"), ("Nouveau bagage", "Nouveau bagage"), ("Nouveau colis", "Nouveau colis"), ("Colis reçu", "Colis reçu"), ("Retard voyage", "Retard voyage"), ("Annulation voyage", "Annulation voyage")])
    message = models.TextField(blank=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/smsPredefinis/?search=&status=&ordering=&page=
POST   /api/bus/smsPredefinis/
GET    /api/bus/smsPredefinis/{id}/
PATCH  /api/bus/smsPredefinis/{id}/
DELETE /api/bus/smsPredefinis/{id}/
POST   /api/bus/smsPredefinis/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/com/com-predefinis` (ou Next.js `app/com/com-predefinis/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Envoi de SMS
- Mène vers : Envoi de SMS
