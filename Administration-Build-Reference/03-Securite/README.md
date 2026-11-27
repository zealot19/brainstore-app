# 03 · Sécurité

Qui peut entrer, et ce que chacun peut faire, module par module.

- `screens/` — 9 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Profils | Les rôles. Chaque profil ouvre des modules, des fonctions dans ces modules, puis des privilèges sur chaque fonction. |
| Utilisateurs | Les comptes de connexion, leurs profils et les agences où ils peuvent travailler. |
| Modules | Les modules installés, leurs versions, licences et politiques de sauvegarde. |
| Sauvegardes | Les points de restauration de chaque module : données (base) ou fichiers (pièces, documents). |
| Import / Export | Les routines de reprise de données : correspondance entre colonnes d'un fichier et champs des tables. |
