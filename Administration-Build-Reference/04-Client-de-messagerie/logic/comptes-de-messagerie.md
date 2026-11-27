# Comptes e-mail

> Client de messagerie · écran `comptes-de-messagerie` · ancre de l'application : `index.html#mail-comptes`

## Objectif

Comptes de messagerie personnels utilisés par Espace personnel › Messagerie et par les envois automatiques (bulletins, alertes).

## Composition de l'écran

- Tableau : Utilisateur · Compte · Serveur · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Tester le compte, Désactiver, Activer, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Désactiver, Activer, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Utilisateur | `utilisateur` | texte |
| Compte | `email` | texte |
| Serveur | `serveur` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Utilisateur | `utilisateur` | select | Oui | Référentiel (liste dynamique) |
| — | Serveur | `serveur` | select |  | Référentiel (liste dynamique) |
| — | E-mail | `email` | email | Oui |  |
| — | Identifiant | `login` | text |  |  |
| — | Mot de passe | `motDePasse` | password |  | Chiffré ; laissé vide = inchangé. |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Désactiver | Actif | **Inactif** | — | — |
| Activer | Inactif | **Actif** | — | — |

## Règles de gestion

- E-mail unique.
- Identifiant par défaut = e-mail.
- Mot de passe chiffré (Fernet/KMS), jamais renvoyé.
- Un compte « système » (no-reply) sert aux envois automatiques.

## Implémentation

- Model `MailAccount(user, server, email, login, password_encrypted, is_active, is_system)`.

### Modèle Django (squelette)

```python
class Compte(TimeStampedModel):
    utilisateur = models.ForeignKey(..., on_delete=models.PROTECT)  # Utilisateur
    serveur = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Serveur
    email = models.EmailField()
    login = models.CharField(max_length=120, blank=True, null=True)
    mot_de_passe = models.CharField(max_length=120, blank=True, null=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Actif"], target="Inactif")
    def off(self, by, note=""):
        AuditLog.record(self, by, "Désactiver", note)

    @transition(field=status, source=["Inactif"], target="Actif")
    def on(self, by, note=""):
        AuditLog.record(self, by, "Activer", note)
```

### API REST

```
GET    /api/admin/comptes/?search=&status=&ordering=&page=
POST   /api/admin/comptes/
GET    /api/admin/comptes/{id}/
PATCH  /api/admin/comptes/{id}/
DELETE /api/admin/comptes/{id}/
POST   /api/admin/comptes/{id}/off/        # Désactiver
POST   /api/admin/comptes/{id}/on/        # Activer
POST   /api/admin/comptes/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/mail/mail-comptes` (ou Next.js `app/mail/mail-comptes/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Utilisateurs, Serveurs, Messagerie
- Mène vers : Serveurs, Messagerie, Utilisateurs
