# Historique

> Surveillance · écran `journal-d-audit` · ancre de l'application : `index.html#surv-historique`

## Objectif

Journal d'audit en lecture seule.

## Composition de l'écran

- Filtres : période, module, utilisateur, statut (Succès / Erreur), recherche.
- Colonnes : Date, Libellé, Serveur (site), Utilisateur, Module, Action, Fonction, Statut, Envoi, Réception, Fichier.
- Clic sur une ligne : panneau dépliant avec ID système, URL de la requête, navigateur, Paramètres, Réponse et Requêtes SQL (boutons « Afficher »).
- Export CSV de la sélection filtrée.

## Règles de gestion

- Journal non modifiable et non supprimable par l'application (table en ajout seul).
- Rétention 24 mois en ligne, puis archivage.
- Les mots de passe et données sensibles sont masqués dans Paramètres et Réponse.

## Implémentation

- Model `AuditEvent(at, site, user, module, action, function, label, status, replication_out, replication_in, file_key, request_id, url, user_agent, params JSONB, response JSONB, queries TEXT, ip)` partitionné par mois.

### Front-end

- Route Angular `/surv/surv-historique` (ou Next.js `app/surv/surv-historique/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Utilisateurs, Déclencheurs
- Mène vers : Déclencheurs, Utilisateurs
