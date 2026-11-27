# Retrait des bagages

> Bagages · écran `remise-des-bagages` · ancre de l'application : `index.html#bag-retrait`

## Objectif

Mode Retrait de l'existant.

## Composition de l'écran

- Champ de recherche : n° de ticket, téléphone ou nom (lecteur de code-barres / QR compatible).
- Carte du bagage : voyage, voyageur, description, statut, photo si jointe.
- Saisie du n° de pièce de la personne qui retire, puis « Remettre ».

## Règles de gestion

- Seuls les bagages « Arrivé » sont remis ; les autres affichent la raison (pas encore arrivé, déjà retiré, annulé).

## Implémentation

- GET /api/bus/baggage/lookup?q= ; POST /api/bus/baggage/{id}/withdraw {id_no}.

### Front-end

- Route Angular `/bag/bag-retrait` (ou Next.js `app/bag/bag-retrait/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Bagages
- Mène vers : Bagages
