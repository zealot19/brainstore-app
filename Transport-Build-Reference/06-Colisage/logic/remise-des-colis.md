# Livraison

> Colisage · écran `remise-des-colis` · ancre de l'application : `index.html#col-livraison`

## Objectif

Mode Livraison de l'existant.

## Composition de l'écran

- Recherche par n° de colis, téléphone ou nom du destinataire.
- Carte : expéditeur, destinataire, contenu, montant dû si « Payé à l'arrivée ».
- Saisie du n° de CNI de la personne qui retire, encaissement éventuel, « Livrer ».

## Règles de gestion

- Seuls les colis « Reçu » sont livrables.
- Si payé à l'arrivée : session de caisse ouverte obligatoire.
- Frais de magasinage au-delà de 7 jours (proposition, paramétrable).

## Implémentation

- POST /api/bus/parcels/{id}/deliver {id_no, cash_session?}.

### Front-end

- Route Angular `/col/col-livraison` (ou Next.js `app/col/col-livraison/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Colis, Réception
- Mène vers : Colis
