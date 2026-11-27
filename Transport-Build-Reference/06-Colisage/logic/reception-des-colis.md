# Réception

> Colisage · écran `reception-des-colis` · ancre de l'application : `index.html#col-reception`

## Objectif

Mode Réception de l'existant.

## Composition de l'écran

- Liste des colis « Expédié » de voyages arrivés (ou démarrés) à destination de l'agence.
- Par ligne : nombre reçu, nombre perdu, nombre endommagé ; « Réceptionner » ou « Réceptionner tout ».

## Règles de gestion

- Reçus + perdus + endommagés = nombre de colis.
- Statut « Reçu » ; si perdu = nombre total ⇒ « Perdu » ; endommagés > 0 ⇒ incident tracé.
- SMS au destinataire « Colis arrivé ».

## Implémentation

- POST /api/bus/parcels/{id}/receive {received, lost, damaged}.

### Front-end

- Route Angular `/col/col-reception` (ou Next.js `app/col/col-reception/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Colis, Expédition
- Mène vers : Livraison, Colis
