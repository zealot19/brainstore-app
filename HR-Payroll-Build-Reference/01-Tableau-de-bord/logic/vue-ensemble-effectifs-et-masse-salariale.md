# Tableau de bord

> Tableau de bord · écran `vue-ensemble-effectifs-et-masse-salariale` · ancre de l'application : `index.html#tableau-de-bord`

## Objectif

Écran d'accueil du module. Il agrège en lecture seule les indicateurs calculés à partir des contrats, des bulletins et des paiements, et remonte les alertes paramétrées dans Configuration › Paramétrage › Notifications.

## Composition de l'écran

- 6 tuiles KPI : Permanents, Temporaires, Stagiaires, Sous-traitants, Masse salariale (12 mois), Salaire du mois. Chaque tuile est cliquable et ouvre la liste filtrée correspondante.
- Graphique « Évolution de la masse salariale » : brut et net mensuels sur 12 mois glissants.
- Barres « Effectif par agence ».
- Liste « Alertes RH » : fin de contrat, fin de période d'essai, anniversaires, départ à la retraite, avancement d'échelon, expiration de documents.
- Actions rapides : Nouvel employé, Lancer la paie, Saisir un congé.

## Règles de gestion

- Permanents = contrats En cours dont le type de contrat est « Permanent » (Configuration › Types de contrat).
- Temporaires = contrats En cours de type « Temporaire ».
- Stagiaires = stages au statut En cours. Sous-traitants = personnel extérieur En cours.
- Masse salariale = Σ brut des bulletins Validés ou Clôturés de l'année. Salaire du mois = Σ net du mois courant.
- Une alerte apparaît quand la date cible − aujourd'hui ≤ délai paramétré (ex. Fin contrat (Jr) = 30).

## Implémentation

- GET /api/hr/dashboard?periode=YYYY-MM renvoie {kpis, serieMasse[12], parAgence[], alertes[]}.
- Les alertes sont calculées par une tâche planifiée quotidienne (Celery beat) et stockées dans `Notification` pour alimenter aussi la cloche de notifications globale.
- Mise en cache 5 min (Redis) ; invalidation sur clôture de paie.

### Front-end

- Route Angular `/dash/tableau-de-bord` (ou Next.js `app/dash/tableau-de-bord/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Paramétrage
- Mène vers : Personnel employé, Personnel extérieur, Stagiaires, Salaires, Paiements, Congés
