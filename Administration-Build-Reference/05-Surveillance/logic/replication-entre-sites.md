# Réplication

> Surveillance · écran `replication-entre-sites` · ancre de l'application : `index.html#surv-replication`

## Objectif

Pilotage de la réplication des opérations entre agences (mode multi-sites / hors-ligne).

## Composition de l'écran

- Paramètres du serveur : nom, adresse, identifiant (repris du Paramétrage).
- Statut de connexion, opérations en attente (« Progression : 198 requêtes »).
- Boutons : Connexion (test), Exporter (envoyer la file), Importer (recevoir).
- Journal des derniers lots : date, sens, nombre d'opérations, résultat.

## Règles de gestion

- Les opérations sont envoyées dans l'ordre (horodatage + numéro de séquence par site).
- Conflits : la dernière écriture gagne, sauf règles métier (ex. un bulletin clôturé n'est jamais écrasé) ; conflit consigné.
- Un lot est idempotent (identifiant de lot) ; échec partiel = opérations en erreur restent en file.
- Synchronisation automatique toutes les 15 min si connecté (proposition).

## Implémentation

- Models `ReplicationQueue(seq, site, op JSONB, status, attempts)`, `ReplicationBatch(direction, started_at, ops, status, errors)` ; transport HTTPS signé (HMAC) vers l'API centrale.

### Front-end

- Route Angular `/surv/surv-replication` (ou Next.js `app/surv/surv-replication/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Paramétrage, Déclencheurs
- Mène vers : Déclencheurs, Paramétrage
