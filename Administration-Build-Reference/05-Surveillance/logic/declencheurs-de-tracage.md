# Déclencheurs

> Surveillance · écran `declencheurs-de-tracage` · ancre de l'application : `index.html#surv-declencheurs`

## Objectif

Configuration de l'audit fonctionnel : quelles actions de quels écrans sont enregistrées et lesquelles partent vers les autres sites.

## Composition de l'écran

- Tableau : Module · Action · Fonctions · Libellé · Réplication · Statut · Actions.
- Barre d'outils : Rechercher, filtre segmenté (Actif / Inactif), Recharger, Nouveau.
- Actions de ligne : Modifier et menu ••• (Détail, Modifier, Désactiver, Activer, Dupliquer, Supprimer).
- Sélection multiple : barre flottante avec Désactiver, Activer, Supprimer.
- Formulaire en feuille modale, menu Actions : Remplir avec un exemple, Réinitialiser, Joindre un document, Voir le détail, Spécification.

## Colonnes du tableau

| Colonne | Source | Format |
|---|---|---|
| Module | `module` | texte |
| Action | `action` | code |
| Fonctions | `fonctions` | texte |
| Libellé | `libelle` | texte |
| Réplication | `replication` | chip |
| Statut | `statut` | status |

## Champs du formulaire

| Étape | Champ | Clé | Type | Requis | Options / remarque |
|---|---|---|---|---|---|
| — | Module | `module` | select |  | Référentiel (liste dynamique) |
| — | Action (écran / contrôleur) | `action` | text | Oui | ex. salaires, payments, colis |
| — | Fonctions tracées | `fonctions` | chips |  | create / edit / delete / valid / invalid / lock / unlock / attrib / simulation / open / close / update / deliver / cancel / login / restore / suspend / stop |
| — | Libellé | `libelle` | text | Oui |  |
| — | Statut | `statut` | seg |  | Actif / Inactif |
| — | Réplication | `replication` | seg |  | Non / Envoi / Réception / Envoi/Réception |
| — | Modèle du message | `template` | textarea |  | Variables : {utilisateur} {fonction} {action} {id} {date} |

## Statuts et actions

| Action | Depuis | Vers | Confirmation / saisie | Effet de bord |
|---|---|---|---|---|
| Désactiver | Actif | **Inactif** | — | — |
| Activer | Inactif | **Actif** | — | — |

## Règles de gestion

- (module, action) unique.
- Au moins une fonction cochée.
- Réplication « Envoi » : l'opération est mise dans la file de réplication ; « Réception » : le site accepte ces opérations venant d'autres sites.
- Les événements de sécurité (connexion, échec, verrouillage, changement de droits) sont toujours tracés, sans déclencheur.

## Implémentation

- Model `AuditTrigger(module, action, functions[], label, replication NONE|SEND|RECEIVE|BOTH, message_template, is_active)` ; middleware/ signal post-transition qui consulte un cache des déclencheurs.

### Modèle Django (squelette)

```python
class Declencheur(TimeStampedModel):
    module = models.ForeignKey(..., on_delete=models.PROTECT, null=True, blank=True)  # Module
    action = models.CharField(max_length=120)
    fonctions = models.ManyToManyField('Allowance', blank=True)
    libelle = models.CharField(max_length=120)
    statut = models.CharField(max_length=40, choices=[("Actif", "Actif"), ("Inactif", "Inactif")])
    replication = models.CharField(max_length=40, choices=[("Non", "Non"), ("Envoi", "Envoi"), ("Réception", "Réception"), ("Envoi/Réception", "Envoi/Réception")])
    template = models.TextField(blank=True)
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
GET    /api/admin/declencheurs/?search=&status=&ordering=&page=
POST   /api/admin/declencheurs/
GET    /api/admin/declencheurs/{id}/
PATCH  /api/admin/declencheurs/{id}/
DELETE /api/admin/declencheurs/{id}/
POST   /api/admin/declencheurs/{id}/off/        # Désactiver
POST   /api/admin/declencheurs/{id}/on/        # Activer
POST   /api/admin/declencheurs/bulk/{action}/   # sélection multiple
```

### Front-end

- Route Angular `/surv/surv-declencheurs` (ou Next.js `app/surv/surv-declencheurs/page.tsx`).
- Composants : `PageHeader`, `DataTable` (tri, recherche, pagination, sélection), `RowMenu`, `BulkBar`, `Sheet` + `FormWizard`, `DetailSheet`, `StatusPill`.
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Historique, Réplication
- Mène vers : Historique, Réplication
