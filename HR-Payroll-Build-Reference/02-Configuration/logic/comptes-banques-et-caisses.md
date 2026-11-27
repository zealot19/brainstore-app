# Trésorerie

> Configuration · écran `comptes-banques-et-caisses` · ancre de l'application : `index.html#conf-tresorerie`

## Objectif

Comptes de trésorerie utilisés comme source des paiements (salaires, congés, missions, prêts).

## Composition de l'écran

- Tableau : Type · Code · Libellé · Numéro (RIB) · Compte comptable · Actions.
- Barre d'outils : Rechercher, filtre segmenté, Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Type | `type` | chip |
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Numéro (RIB) | `numero` | texte |
| Compte comptable | `compte` | code |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Type | `type` | seg |  | Banque / Caisse |
| — | Code | `code` | text | Oui |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Numéro de compte / RIB | `numero` | text |  | Affiché selon un autre champ |
| — | Compte comptable (OHADA) | `compte` | text | Oui | Classe 52 (banques) ou 57 (caisses). |
| — | Adresse | `adresse` | textarea |  |  |

## Règles de gestion

- Compte comptable commençant par 52 pour Banque, 57 pour Caisse (plan OHADA).
- RIB obligatoire pour une banque utilisée en virement.

## Implémentation

- Model `Treasury(type enum, code, label, number, gl_account, address)`; lien vers G-Accounting pour la génération des écritures.

### Modèle Django (squelette)

```python
class Tresor(TimeStampedModel):
    type = models.CharField(max_length=40, choices=[("Banque", "Banque"), ("Caisse", "Caisse")])
    code = models.CharField(max_length=120)
    libelle = models.CharField(max_length=120)
    numero = models.CharField(max_length=120, blank=True, null=True)
    compte = models.CharField(max_length=120)
    adresse = models.TextField(blank=True)
    company = models.ForeignKey("core.Company", on_delete=models.CASCADE)
```

### API REST

```
GET    /api/hr/tresors/?search=&status=&ordering=&page=
POST   /api/hr/tresors/
GET    /api/hr/tresors/{id}/
PATCH  /api/hr/tresors/{id}/
DELETE /api/hr/tresors/{id}/
POST   /api/hr/tresors/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/conf/conf-tresorerie` (ou Next.js `app/conf/conf-tresorerie/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paiements
- Mène vers : Paiements, Partenaires
