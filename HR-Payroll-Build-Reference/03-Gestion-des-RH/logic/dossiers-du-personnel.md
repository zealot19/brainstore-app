# Personnel

> Gestion des RH · écran `dossiers-du-personnel` · ancre de l'application : `index.html#rh-personnel`

## Objectif

Fiche « personne » indépendante du contrat : une personne peut avoir plusieurs contrats successifs (employé, stagiaire, extérieur).

## Composition de l'écran

- Formulaire assistant en 4 étapes : Présentation, Identification, Contacts, Autres.
- Actions de ligne : Modifier, Ouvrir le dossier (expériences, études, enfants, documents), Créer un contrat, Désactiver/Réactiver, Supprimer.
- Tableau : Matricule · Nom · Sexe · Âge · Statut civil · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Ouvrir le dossier, Créer un contrat, Désactiver, Réactiver, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Désactiver, Réactiver, Supprimer.
- Formulaire assistant en 4 étapes (Présentation → Identification → Contacts → Autres), menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Matricule | `matricule` | code |
| Nom | `_nom` | person |
| Sexe | `sexe` | texte |
| Âge | `_age` (calculée) | num |
| Statut civil | `statutCivil` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| Présentation | Matricule | `matricule` | text |  | Généré automatiquement si vide. |
| Présentation | Nom | `nom` | text | Oui |  |
| Présentation | Prénom | `prenom` | text | Oui |  |
| Présentation | Pays de naissance | `pays` | select |  | Cameroun / Tchad / RCA / Nigeria / Gabon / Congo / France |
| Présentation | Date de naissance | `dateNaissance` | date | Oui |  |
| Présentation | Lieu de naissance | `lieu` | text |  |  |
| Présentation | Sexe | `sexe` | seg |  | Masculin / Féminin |
| Présentation | Statut civil | `statutCivil` | select |  | Célibataire / Marié(e) / Divorcé(e) / Veuf(ve) |
| Présentation | Nombre d'enfants | `enfants` | number |  |  |
| Identification | CNI / Titre de séjour | `cni` | text |  |  |
| Identification | Délivrée à | `cniDelivre` | text |  |  |
| Identification | Délivrée le | `cniLe` | date |  |  |
| Identification | Expire le | `cniExpire` | date |  |  |
| Identification | Passeport | `passport` | text |  |  |
| Identification | Permis de conduire | `permis` | text |  |  |
| Identification | N° sécurité sociale (CNPS) | `cnps` | text |  |  |
| Identification | Date d'immatriculation | `cnpsDate` | date |  |  |
| Identification | Centre d'enregistrement | `centre` | text |  |  |
| Contacts | Banque | `banque` | select |  | Référentiel (liste dynamique) |
| Contacts | Compte principal (RIB) | `comptePrincipal` | text |  |  |
| Contacts | Téléphone 1 | `tel1` | text | Oui |  |
| Contacts | Téléphone 2 | `tel2` | text |  |  |
| Contacts | E-mail | `email` | email |  |  |
| Contacts | Adresse | `adresse` | text |  |  |
| Autres | Nom du père | `pere` | text |  |  |
| Autres | Nom de la mère | `mere` | text |  |  |
| Autres | Nom du conjoint | `conjoint` | text |  |  |
| Autres | Personne à prévenir | `proche` | text |  |  |
| Autres | Commentaires | `commentaires` | textarea |  |  |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Désactiver | Actif | **Inactif** | Le salarié n'apparaîtra plus dans les listes de sélection. | — |
| Réactiver | Inactif | **Actif** | — | — |

## Règles de gestion

- Matricule unique ; généré selon Paramétrage si mode Automatique.
- Âge ≥ 14 ans à la date d'embauche (âge minimum légal).
- Alerte si CNI expirée ou expirant sous « Exp documents (Jr) ».
- Suppression impossible si la personne a un contrat ou un bulletin : utiliser Désactiver.

## Implémentation

- Models `Person(...)`, `PersonExperience`, `PersonEducation`, `PersonChild`, `PersonDocument(file S3, type, expires_at)`.
- Fichiers stockés sur S3 (pré-signés), virus-scan à l'upload.

### Modèle Django (squelette)

```python
class Personnel(TimeStampedModel):
    matricule = models.CharField(max_length=120, blank=True, null=True)
    nom = models.CharField(max_length=120)
    prenom = models.CharField(max_length=120)
    pays = models.CharField(max_length=40, choices=[("Cameroun", "Cameroun"), ("Tchad", "Tchad"), ("RCA", "RCA"), ("Nigeria", "Nigeria"), ("Gabon", "Gabon"), ("Congo", "Congo"), ("France", "France")])
    date_naissance = models.DateField()
    lieu = models.CharField(max_length=120, blank=True, null=True)
    sexe = models.CharField(max_length=40, choices=[("Masculin", "Masculin"), ("Féminin", "Féminin")])
    statut_civil = models.CharField(max_length=40, choices=[("Célibataire", "Célibataire"), ("Marié(e)", "Marié(e)"), ("Divorcé(e)", "Divorcé(e)"), ("Veuf(ve)", "Veuf(ve)")])
    enfants = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    cni = models.CharField(max_length=120, blank=True, null=True)
    cni_delivre = models.CharField(max_length=120, blank=True, null=True)
    cni_le = models.DateField(blank=True, null=True)
    cni_expire = models.DateField(blank=True, null=True)
    passport = models.CharField(max_length=120, blank=True, null=True)
    permis = models.CharField(max_length=120, blank=True, null=True)
    cnps = models.CharField(max_length=120, blank=True, null=True)
    cnps_date = models.DateField(blank=True, null=True)
    centre = models.CharField(max_length=120, blank=True, null=True)
    banque = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Banque
    compte_principal = models.CharField(max_length=120, blank=True, null=True)
    tel1 = models.CharField(max_length=120)
    tel2 = models.CharField(max_length=120, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    adresse = models.CharField(max_length=120, blank=True, null=True)
    pere = models.CharField(max_length=120, blank=True, null=True)
    mere = models.CharField(max_length=120, blank=True, null=True)
    conjoint = models.CharField(max_length=120, blank=True, null=True)
    proche = models.CharField(max_length=120, blank=True, null=True)
    commentaires = models.TextField(blank=True)
    status = FSMField(default="Actif", choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

```python
    @transition(field=status, source=["Actif"], target="Inactif")
    def desact(self, by, note=""):
        AuditLog.record(self, by, "Désactiver", note)

    @transition(field=status, source=["Inactif"], target="Actif")
    def react(self, by, note=""):
        AuditLog.record(self, by, "Réactiver", note)
```

### API REST

```
GET    /api/hr/personnel/?search=&status=&ordering=&page=
POST   /api/hr/personnel/
GET    /api/hr/personnel/{id}/
PATCH  /api/hr/personnel/{id}/
DELETE /api/hr/personnel/{id}/
POST   /api/hr/personnel/{id}/desact/        # Désactiver
POST   /api/hr/personnel/{id}/react/        # Réactiver
POST   /api/hr/personnel/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/rh/rh-personnel` (ou Next.js `app/rh/rh-personnel/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Dossier salarié, Stagiaires, Liste du personnel
- Mène vers : Dossier salarié, Personnel employé
