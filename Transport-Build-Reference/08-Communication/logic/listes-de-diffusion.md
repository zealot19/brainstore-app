# Listes de diffusion

> Communication · écran `listes-de-diffusion` · ancre de l'application : `index.html#com-listes`

## Objectif

Listes de diffusion de l'existant (Liste des contacts).

## Composition de l'écran

- Tableau : Type · Code · Libellé · Contacts · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Contacts | `_n` (calculée) | num |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type de liste | `type` | select |  | Personnels / Clients / Réservations / Expéditeurs / Destinataires / Manuelle |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Période | `periode` | select |  | Aucune / Date de création / Date de départ / Date d'arrivée |
| — | Date début | `debut` | date |  |  |
| — | Date fin | `fin` | date |  |  |
| — | Statut | `statut` | seg |  | Actif / Inactif |

## Règles de gestion

- Listes dynamiques : recalculées à l'envoi selon le type et la période (ex. voyageurs partis entre deux dates).
- Liste manuelle : contacts saisis (nom, téléphone).

## Implémentation

- Model `SmsList(type, code, label, period_field, date_from, date_to, active)` + `SmsListContact(list, name, phone)`.

### Modèle Django (squelette)

```python
class SmsListe(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Personnels", "Personnels"), ("Clients", "Clients"), ("Réservations", "Réservations"), ("Expéditeurs", "Expéditeurs"), ("Destinataires", "Destinataires"), ("Manuelle", "Manuelle")])
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    periode = models.CharField(max_length=40, choices=[("Aucune", "Aucune"), ("Date de création", "Date de création"), ("Date de départ", "Date de départ"), ("Date d'arrivée", "Date d'arrivée")])
    debut = models.DateField(blank=True, null=True)
    fin = models.DateField(blank=True, null=True)
    statut = models.CharField(max_length=40, choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/bus/smsListes/?search=&status=&ordering=&page=
POST   /api/bus/smsListes/
GET    /api/bus/smsListes/{id}/
PATCH  /api/bus/smsListes/{id}/
DELETE /api/bus/smsListes/{id}/
POST   /api/bus/smsListes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/com/com-listes` (ou Next.js `app/com/com-listes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Envoi de SMS
- Mène vers : Envoi de SMS
