# Modules

> Sécurité · écran `modules-et-licences` · ancre de l'application : `index.html#sec-modules`

## Objectif

Cycle de vie des modules : installation / mise à jour par paquet, licence, configuration de sauvegarde, désinstallation.

## Composition de l'écran

- Cartes par module : icône, version, date d'installation, dernière mise à jour, licence (jours restants, barre).
- Bouton « Ajouter un module / mise à jour » : dépôt d'un paquet (.zip signé) → contrôle → installation avec progression.
- Actions : Configuration (sauvegarde des données / fichiers : Jamais, Après 1 semaine…, Quota max Mo, Quota d'alerte Mo), Renouveler la licence (code), Désinstaller (sauf Administration), Détail.

## Règles de gestion

- Paquet signé par l'éditeur ; version > version installée ; migrations exécutées en transaction ; sauvegarde automatique avant mise à jour.
- Code de licence : format XXXX-XXXX-XXXX-XXXX, vérifié par signature (module, société, date d'expiration).
- Licence expirée : module en lecture seule ; alerte 30 jours avant.
- Désinstaller exige une sauvegarde de moins de 24 h et la saisie du nom du module ; Administration ne se désinstalle pas.
- Quota d'alerte < quota max.

## Implémentation

- Models `InstalledModule(code, name, version, installed_at, updated_at, licence_key, licence_expires_on, backup_data_every, backup_files_every, quota_max_mb, quota_alert_mb)`, `ModuleUpdateJob`.

### Front-end

- Route Angular `/secu/sec-modules` (ou Next.js `app/secu/sec-modules/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Profils, Sauvegardes
- Mène vers : Sauvegardes, Profils
