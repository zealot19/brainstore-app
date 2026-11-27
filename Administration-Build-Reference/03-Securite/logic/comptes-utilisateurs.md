# Utilisateurs

> Sécurité · écran `comptes-utilisateurs` · ancre de l'application : `index.html#sec-utilisateurs`

## Objectif

Gestion des comptes de connexion à l'ERP.

## Composition de l'écran

- Assistant 3 étapes : Identité, Contacts, Accès (profils et agences en puces — doubles listes dans l'existant).
- Actions : Voir les droits effectifs, Réinitialiser le mot de passe, Activité de l'utilisateur, Verrouiller, Déverrouiller, Désactiver, Réactiver.
- Tableau : Matricule · Nom et prénom · Identifiant · Profils · Agence · Dernière connexion · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Verrouillé / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Voir les droits effectifs, Réinitialiser le mot de passe, Activité de l'utilisateur, Verrouiller le compte, Déverrouiller, Désactiver, Réactiver, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Déverrouiller, Désactiver, Réactiver.
- Formulaire assistant en 3 étapes (Identité → Contacts → Accès), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Matricule | `matricule` | code |
| Nom et prénom | `_nom` | user |
| Identifiant | `login` | code |
| Profils | `profils` | texte |
| Agence | `agence` | texte |
| Dernière connexion | `derniereConnexion` | datetime |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Identité | Civilité | `civilite` | seg |  | M. / Mme |
| Identité | Nom | `nom` | text | Oui |  |
| Identité | Prénom | `prenom` | text |  |  |
| Identité | Matricule | `matricule` | text |  | Auto si vide (USE000). |
| Identité | Fonction | `fonction` | text |  |  |
| Identité | Date de naissance | `dateNaissance` | date |  |  |
| Identité | Lieu de naissance | `lieu` | text |  |  |
| Contacts | E-mail professionnel | `emailPro` | email | Oui |  |
| Contacts | Téléphone professionnel | `telPro` | text |  |  |
| Contacts | E-mail personnel | `emailPerso` | email |  |  |
| Contacts | Téléphone personnel | `telPerso` | text |  |  |
| Contacts | Adresse | `adresse` | textarea |  |  |
| Accès | Super administrateur | `superAdmin` | toggle |  | Tous les droits, sans profil. |
| Accès | Identifiant de connexion | `login` | text | Oui |  |
| Accès | Mot de passe | `motDePasse` | password |  | Vide = lien d'activation envoyé. |
| Accès | Profils | `profils` | chips |  | Référentiel (liste dynamique) |
| Accès | Agence principale | `agence` | select | Oui | Référentiel (liste dynamique) |
| Accès | Agences autorisées | `agences` | chips |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Verrouiller le compte | Actif | **Verrouillé** | Motif : Motif du verrouillage | — |
| Déverrouiller | Verrouillé | **Actif** | — | `resetFails` |
| Désactiver | Actif, Verrouillé | **Inactif** | L'utilisateur ne pourra plus se connecter. Ses sessions ouvertes sont fermées. | — |
| Réactiver | Inactif | **Actif** | — | — |

## Règles de gestion

- Identifiant unique, minuscules, 3–30 caractères [a-z0-9._-].
- Mot de passe ≥ longueur minimale du Paramétrage, haché (Argon2) ; jamais renvoyé par l'API.
- Agence principale ∈ agences autorisées (ajoutée automatiquement).
- Super administrateur : réservé aux super administrateurs ; au moins un super administrateur actif doit toujours exister ; le compte « admin » n'est pas supprimable.
- Verrouillage automatique après N échecs (Paramétrage) ; déverrouiller remet le compteur à 0.
- Un utilisateur peut être lié à une fiche Personnel G-HR (même matricule).

## Implémentation

- Model `User(AbstractBaseUser)` + `UserProfile` M2M + `UserBranch` M2M ; sessions en base pour pouvoir les fermer.

### Modèle Django (squelette)

```python
class User(TimeStampedModel):
    civilite = models.CharField(max_length=40, choices=[("M.", "M."), ("Mme", "Mme")])
    nom = models.CharField(max_length=120)
    prenom = models.CharField(max_length=120, blank=True, null=True)
    matricule = models.CharField(max_length=120, blank=True, null=True)
    fonction = models.CharField(max_length=120, blank=True, null=True)
    date_naissance = models.DateField(blank=True, null=True)
    lieu = models.CharField(max_length=120, blank=True, null=True)
    email_pro = models.EmailField()
    tel_pro = models.CharField(max_length=120, blank=True, null=True)
    email_perso = models.EmailField(blank=True, null=True)
    tel_perso = models.CharField(max_length=120, blank=True, null=True)
    adresse = models.TextField(blank=True)
    super_admin = models.BooleanField(default=False)
    login = models.CharField(max_length=120)
    mot_de_passe = models.CharField(max_length=120, blank=True, null=True)
    profils = models.ManyToManyField('Allowance', blank=True)
    agence = models.ForeignKey(..., on_delete=models.PROTECT)  # Agence principale
    agences = models.ManyToManyField('Allowance', blank=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Verrouillé", "Verrouillé"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Actif"], target="Verrouillé")
    def lock(self, by, note=""):
        AuditLog.record(self, by, "Verrouiller le compte", note)

    @transition(field=status, source=["Verrouillé"], target="Actif")
    def unlock(self, by, note=""):
        AuditLog.record(self, by, "Déverrouiller", note)
        services.resetFails(self)

    @transition(field=status, source=["Actif", "Verrouillé"], target="Inactif")
    def off(self, by, note=""):
        AuditLog.record(self, by, "Désactiver", note)

    @transition(field=status, source=["Inactif"], target="Actif")
    def on(self, by, note=""):
        AuditLog.record(self, by, "Réactiver", note)
```

### API REST

```
GET    /api/admin/users/?search=&status=&ordering=&page=
POST   /api/admin/users/
GET    /api/admin/users/{id}/
PATCH  /api/admin/users/{id}/
DELETE /api/admin/users/{id}/
POST   /api/admin/users/{id}/lock/        # Verrouiller le compte
POST   /api/admin/users/{id}/unlock/        # Déverrouiller
POST   /api/admin/users/{id}/off/        # Désactiver
POST   /api/admin/users/{id}/on/        # Réactiver
POST   /api/admin/users/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/secu/sec-utilisateurs` (ou Next.js `app/secu/sec-utilisateurs/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Agences, Profils, Comptes e-mail, Historique
- Mène vers : Profils, Agences, Historique, Comptes e-mail
