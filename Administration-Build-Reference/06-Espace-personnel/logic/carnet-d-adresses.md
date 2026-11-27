# Carnet d'adresses

> Espace personnel · écran `carnet-d-adresses` · ancre de l'application : `index.html#perso-contacts`

## Objectif

Annuaire de contacts (barre de recherche « Rechercher un contact » de l'en-tête).

## Composition de l'écran

- Tableau : Nom et fonction · Entreprise · Courriel et contact · Portée · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Publique / Privée), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Écrire un e-mail, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Nom et fonction | `_n` (calculée) | texte |
| Entreprise | `entreprise` | texte |
| Courriel et contact | `_c` (calculée) | texte |
| Portée | `portee` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type d'adresse | `portee` | seg |  | Publique / Privée |
| — | Nom | `nom` | text | Oui |  |
| — | Prénom | `prenom` | text |  |  |
| — | E-mail personnel | `emailPerso` | email |  |  |
| — | Téléphone personnel | `telPerso` | text |  |  |
| — | Entreprise | `entreprise` | text |  |  |
| — | Fonction | `fonction` | text |  |  |
| — | E-mail professionnel | `emailPro` | email |  |  |
| — | Téléphone professionnel | `telPro` | text |  |  |

## Règles de gestion

- Publique : visible par tous les utilisateurs de la société ; Privée : seulement par son propriétaire.
- Au moins un moyen de contact (e-mail ou téléphone).

## Implémentation

- Model `Contact(owner, scope PUBLIC|PRIVATE, last_name, first_name, personal_email, personal_phone, company_name, job_title, work_email, work_phone)`.

### Modèle Django (squelette)

```python
class Contact(TimeStampedModel):
    portee = models.CharField(max_length=40, choices=[("Publique", "Publique"), ("Privée", "Privée")])
    nom = models.CharField(max_length=120)
    prenom = models.CharField(max_length=120, blank=True, null=True)
    email_perso = models.EmailField(blank=True, null=True)
    tel_perso = models.CharField(max_length=120, blank=True, null=True)
    entreprise = models.CharField(max_length=120, blank=True, null=True)
    fonction = models.CharField(max_length=120, blank=True, null=True)
    email_pro = models.EmailField(blank=True, null=True)
    tel_pro = models.CharField(max_length=120, blank=True, null=True)
    status = FSMField(default="Publique", choices=[("Publique", "Publique"), ("Privée", "Privée")])
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/admin/contacts/?search=&status=&ordering=&page=
POST   /api/admin/contacts/
GET    /api/admin/contacts/{id}/
PATCH  /api/admin/contacts/{id}/
DELETE /api/admin/contacts/{id}/
POST   /api/admin/contacts/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/perso/perso-contacts` (ou Next.js `app/perso/perso-contacts/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Mon profil, Messagerie
- Mène vers : Messagerie
