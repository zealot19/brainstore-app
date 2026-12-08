# Modèles de saisie

> Configurations · écran `modeles-de-saisie` · ancre de l'application : `index.html#conf-modeles`

## Objectif

Modèles de saisie de l'existant (Edition Modèle, Flux Entrée/Sortie, Gestionnaires).

## Composition de l'écran

- Action « Lignes du modèle » : tableau des flux — type (Débit, Crédit, Équilibre débit, Équilibre crédit), obligatoire, comptes autorisés (liste de numéros ou préfixes), libellé, montant par défaut, commentaire ; ajout, modification, ordre, suppression.
- Tableau : Code · Libellé · Groupe · Édition · Lignes · Agence · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Lignes du modèle (flux), Saisir avec ce modèle, Désactiver, Activer, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Désactiver, Activer, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Code | `code` | code |
| Libellé | `libelle` | texte |
| Groupe | `groupe` | chip |
| Édition | `typeEdit` | texte |
| Lignes | `_n` (calculée) | num |
| Agence | `agence` | texte |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Agence | `agence` | select |  | Référentiel (liste dynamique) |
| — | Code | `code` | text | Oui |  |
| — | Type d'édition | `typeEdit` | select |  | Édition libre / Édition contrôlée |
| — | Groupe | `groupe` | text |  |  |
| — | Libellé | `libelle` | text | Oui |  |
| — | Pièces justificatives attendues (une par ligne) | `pieces` | textarea |  |  |
| — | Description | `description` | textarea |  |  |
| — | Gestionnaires (utilisateurs autorisés) | `gestionnaires` | chips |  | Référentiel (liste dynamique) |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Désactiver | Actif | **Inactif** | — | — |
| Activer | Inactif | **Actif** | — | — |

## Règles de gestion

- Au moins une ligne au débit et une au crédit (ou une ligne d'équilibre).
- Au plus une ligne « Équilibre » ; elle reçoit automatiquement la différence débit/crédit.
- Édition contrôlée : à la saisie, les lignes ne peuvent être ni ajoutées ni supprimées et chaque compte doit appartenir à la liste autorisée de sa ligne.
- Seuls les gestionnaires voient le modèle dans la saisie.

## Implémentation

- Models `EntryTemplate(code, label, group, edit_mode, branch?, required_documents, description, active)` + `EntryTemplateLine(template, position, side, required, allowed_accounts[], label, default_amount, comment)` + M2M managers.

### Modèle Django (squelette)

```python
class Modele(TimeStampedModel):
    agence = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Agence
    code = models.CharField(max_length=120)
    type_edit = models.CharField(max_length=40, choices=[("Édition libre", "Édition libre"), ("Édition contrôlée", "Édition contrôlée")])
    groupe = models.CharField(max_length=120, blank=True, null=True)
    libelle = models.CharField(max_length=120)
    pieces = models.TextField(blank=True)
    description = models.TextField(blank=True)
    gestionnaires = models.ManyToManyField('Allowance', blank=True)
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
GET    /api/acc/modeles/?search=&status=&ordering=&page=
POST   /api/acc/modeles/
GET    /api/acc/modeles/{id}/
PATCH  /api/acc/modeles/{id}/
DELETE /api/acc/modeles/{id}/
POST   /api/acc/modeles/{id}/off/        # Désactiver
POST   /api/acc/modeles/{id}/on/        # Activer
POST   /api/acc/modeles/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Django `/conf/conf-modeles/` (templates) ou Next.js `app/conf/conf-modeles/page.tsx`.
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Opérations
- Mène vers : Opérations
