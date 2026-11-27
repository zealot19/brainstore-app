# BrainStore ERP — module Administration (Django)

Reconstruction en Django « tout serveur » du module **Administration** décrit dans
`../Administration-Build-Reference/` (écrans, spécification backend) et
`../architecture-and-sync.md` (architecture hub-and-spoke, synchronisation).

L'interface reprend le prototype à l'identique (`app.css` + balisage du moteur
`engine.js`), rendue par des gabarits Django. Seule différence visuelle : le thème
clair est adouci (les blancs purs `#fff` / `#fbfbfd` sont remplacés par des gris
clairs, voir les jetons `:root` de `apps/ui/static/ui/app.css`).

## Démarrage

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py init_erp      # demande société, ville du siège, e-mail et mot de passe admin
.venv/bin/python manage.py runserver
```

La base ne contient aucune donnée fictive : seulement la société, la devise locale,
l'agence siège, le module Administration, le profil ADMINISTRATEUR et le premier
administrateur. Le jeu de démonstration de la référence sert uniquement aux tests
automatisés (`tests_support/`).
Tests : `.venv/bin/python -m pytest`.

## Organisation

| App | Rôle |
|---|---|
| `core` | Socle multi-société : `BaseModel` (UUID, société, created/updated by, version, suppression logique), Paramétrage, Agences, Devises + taux datés, numérotation, notifications, pièces jointes, chiffrement des secrets |
| `iam` | Utilisateurs, profils, catalogue Module → Fonction → Privilège, évaluation des droits (cache), connexion (échecs, verrouillage, agence, limite de sessions), verrouillage d'écran, mots de passe (politique, historique, liens 24 h) |
| `plateforme` | Modules installés, manifestes, licences signées `XXXX-XXXX-XXXX-XXXX`, paquets signés Ed25519, sauvegardes `.bsk` chiffrées AES-256-GCM + restauration, maintenance, tableau de bord |
| `documents` | Modèles de documents versionnés, rendu Jinja2 sandboxé, en-tête/pied, règle de résolution agence > toutes |
| `dataio` | Routines d'import/export : CSV/XLSX, contrôle d'en-têtes, validation par ligne, modes « tout ou rien » / « lignes valides », rapport |
| `messagerie` | Serveurs et comptes (mot de passe chiffré), tests IMAP/POP/SMTP réels, relève IMAP, envoi SMTP, messages internes |
| `audit` | Déclencheurs, journal append-only, masquage des secrets, export CSV |
| `sync` | Moteur de synchro **porté d'ERP-master** (CDC ChangeLog, apply idempotent, dernier-écrit-gagne, instantané, push/pull) sans DRF + écran Réplication |
| `espace` | Mon profil, messagerie, calendrier, carnet d'adresses |
| `ui` | Coquille, cadre générique « liste + feuille » (`crud.py`), balises de formulaire, `ui.js` |

Règles métier dans `services/` ; les vues valident, appellent un service dans une
transaction et rendent. Erreurs métier : catalogue de l'annexe B (`core/errors.py`).

## Commandes

| Commande | Usage |
|---|---|
| `init_erp` | Initialise une base neuve (société, siège, administrateur) — sans données fictives |
| `sync_once` / `sync_loop` / `bootstrap_from_master` | Agence : cycle de synchro, boucle 90 s, amorçage |
| `mail_sync` | Relève IMAP (toutes les 5 min) |

## Limites connues

- Les autres modules (G-HR, G-Booking…) ne sont pas construits ni installés ; leur catalogue
  de droits (`plateforme/legacy_catalog.json`) servira de manifeste par défaut à leur installation.
  Les routines qui ciblent leurs tables contrôlent l'en-tête et l'aperçu mais n'importent pas.
- Pas de file de tâches (Celery) : sauvegardes, imports et installations s'exécutent
  dans la requête. Les tâches planifiées (sauvegardes, licences, rappels) sont à brancher
  sur cron / le planificateur Windows.
- Les clés de développement de l'éditeur (`var/publisher/`) sont générées localement ;
  en production, fournir la clé publique de l'éditeur et des secrets explicites.
