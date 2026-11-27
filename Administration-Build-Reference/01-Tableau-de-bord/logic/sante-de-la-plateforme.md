# Tableau de bord

> Tableau de bord · écran `sante-de-la-plateforme` · ancre de l'application : `index.html#tableau-de-bord`

## Objectif

Accueil du module Administration : il agrège l'état de la plateforme et regroupe les actions de maintenance (anciens boutons « Vider la cache / les logs / les brouillons » de la barre latérale).

## Composition de l'écran

- Tuiles : Utilisateurs actifs, Comptes verrouillés, Modules et licences, Espace disque (utilisé / quota), Dernière sauvegarde, Erreurs 24 h.
- Graphique « Activité des 14 derniers jours » (actions tracées, erreurs).
- Liste « Modules & licences » avec jours restants.
- Liste « Activité récente » (Historique).
- Carte « Maintenance » : Vider le cache, Vider les logs, Vider les brouillons, avec taille libérée.

## Règles de gestion

- Espace disque = Σ fichiers (pièces jointes, sauvegardes, logs) ; alerte au-delà du quota d'alerte de chaque module.
- Licence : alerte 30 jours avant expiration.
- Vider les logs supprime les journaux techniques (fichiers), pas l'Historique fonctionnel.
- Vider les brouillons supprime les formulaires non enregistrés de plus de 30 jours.

## Implémentation

- GET /api/admin/dashboard/ ; actions POST /api/admin/maintenance/{cache|logs|drafts}/ (droit Maintenance).

### Front-end

- Route Angular `/dash/tableau-de-bord` (ou Next.js `app/dash/tableau-de-bord/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Utilisateurs, Modules, Sauvegardes, Historique, Réplication
