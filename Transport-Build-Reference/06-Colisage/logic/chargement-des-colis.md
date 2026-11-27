# Expédition

> Colisage · écran `chargement-des-colis` · ancre de l'application : `index.html#col-expedition`

## Objectif

Mode Expédition de l'existant.

## Composition de l'écran

- Choix du trajet, de la destination et du voyage (départs du jour).
- Double liste : colis enregistrés pour cette destination (gauche) → chargés dans le véhicule (droite) ; « Tout charger ».
- Bordereau de chargement imprimable (manifeste colis).

## Règles de gestion

- Seuls les colis « Enregistré » de la même destination (arrivée ou escale du trajet) sont proposés.
- Charger ⇒ statut « Expédié », voyage renseigné ; retirer ⇒ « Enregistré ».
- Impossible après le départ du voyage.

## Implémentation

- POST /api/bus/parcels/ship {trip, ids[]} ; POST /api/bus/parcels/unship {ids[]}.

### Front-end

- Route Angular `/col/col-expedition` (ou Next.js `app/col/col-expedition/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Voyages, Colis
- Mène vers : Colis, Réception, Voyages
