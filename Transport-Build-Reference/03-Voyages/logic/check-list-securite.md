# Contrôle avant départ

> Voyages · écran `check-list-securite` · ancre de l'application : `index.html#voy-controle`

## Objectif

Mode Contrôle de l'existant : formulaire de contrôle par voyage.

## Composition de l'écran

- Choix du voyage (départs du jour en attente).
- Sections : Équipage (alcool, tabac, stupéfiants, médicaments incompatibles), Documents de bord (carte grise, assurance, visite technique, carte bleue — pré-remplis d'après les dates d'expiration), Freins (stationnement, principal, secours), Roues (montées, secours, clé, cric et manivelle, cale), Équipements (pharmacie complète, caisse à outils, triangle), Feux (position, route, direction, gabarit), Habitacle (salubrité des sièges, ceintures, pare-brise, lunette arrière, rétroviseurs, chevrons).
- Verdict calculé en direct : Conforme / Non conforme (points bloquants listés). Boutons : Autoriser le départ / Bloquer le départ.

## Règles de gestion

- Bloquants : toute consommation (Oui), tout document manquant ou expiré, tout frein « Mauvais », ceintures « Mauvais ».
- Le contrôle est signé par l'utilisateur ; un seul contrôle valide par voyage (le dernier fait foi).
- Démarrer un voyage sans contrôle conforme est refusé (paramétrable).

## Implémentation

- Model `PreDepartureCheck(trip, items JSONB, verdict, blocking_items[], checked_by, checked_at)`.

### Front-end

- Route Angular `/voy/voy-controle` (ou Next.js `app/voy/voy-controle/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Documents, Voyages
- Mène vers : Voyages, Documents
