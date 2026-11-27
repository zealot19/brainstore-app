# Serveurs

> Client de messagerie · écran `serveurs-de-messagerie` · ancre de l'application : `index.html#mail-serveurs`

## Objectif

Paramètres de connexion des serveurs de messagerie (réception et envoi).

## Composition de l'écran

- Tableau : Désignation · Réception · Envoi · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Connecté / Non testé / Erreur), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Tester la connexion, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire assistant en 2 étapes (Réception → Envoi), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Désignation | `designation` | texte |
| Réception | `_in` (calculée) | texte |
| Envoi | `_out` (calculée) | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Réception | Désignation | `designation` | text | Oui |  |
| Réception | Protocole | `protocole` | seg |  | IMAP / POP |
| Réception | Serveur | `serveurIn` | text | Oui |  |
| Réception | Port | `portIn` | number | Oui |  |
| Réception | Certificat | `certificat` | select |  | Certificat valide / Certificat non validé / Aucun certificat |
| Envoi | Type de serveur | `typeOut` | select |  | Serveur SMTP / Fonction mail / Sendmail |
| Envoi | Serveur | `serveurOut` | text |  | Affiché selon un autre champ |
| Envoi | Port | `portOut` | number |  | Affiché selon un autre champ |
| Envoi | Connexion sécurisée | `securisee` | seg |  | Activée / Désactivée |

## Règles de gestion

- Ports usuels proposés : IMAP 993 (SSL) / 143, POP 995 / 110, SMTP 465 (SSL) / 587 (STARTTLS) / 25.
- « Fonction mail » et « Sendmail » n'ont ni serveur ni port (envoi local).
- Le test ouvre une connexion IMAP/POP et SMTP avec le premier compte rattaché, met à jour le statut et la date du test.
- Serveur utilisé par un compte : non supprimable.

## Implémentation

- Model `MailServer(name, in_protocol, in_host, in_port, in_tls_cert, out_kind, out_host, out_port, out_secure, last_test_at, last_test_ok, last_error)`.

### Modèle Django (squelette)

```python
class Serveur(TimeStampedModel):
    designation = models.CharField(max_length=120)
    protocole = models.CharField(max_length=40, choices=[("IMAP", "IMAP"), ("POP", "POP")])
    serveur_in = models.CharField(max_length=120)
    port_in = models.DecimalField(max_digits=10, decimal_places=2)
    certificat = models.CharField(max_length=40, choices=[("Certificat valide", "Certificat valide"), ("Certificat non validé", "Certificat non validé"), ("Aucun certificat", "Aucun certificat")])
    type_out = models.CharField(max_length=40, choices=[("Serveur SMTP", "Serveur SMTP"), ("Fonction mail", "Fonction mail"), ("Sendmail", "Sendmail")])
    serveur_out = models.CharField(max_length=120, blank=True, null=True)
    port_out = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    securisee = models.CharField(max_length=40, choices=[("Activée", "Activée"), ("Désactivée", "Désactivée")])
    status = FSMField(default="Connecté", choices=[("Connecté", "Connecté"), ("Non testé", "Non testé"), ("Erreur", "Erreur")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/admin/serveurs/?search=&status=&ordering=&page=
POST   /api/admin/serveurs/
GET    /api/admin/serveurs/{id}/
PATCH  /api/admin/serveurs/{id}/
DELETE /api/admin/serveurs/{id}/
POST   /api/admin/serveurs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/mail/mail-serveurs` (ou Next.js `app/mail/mail-serveurs/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Comptes e-mail
- Mène vers : Comptes e-mail
