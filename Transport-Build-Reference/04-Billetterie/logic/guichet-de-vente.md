# Vente de billets

> Billetterie · écran `guichet-de-vente` · ancre de l'application : `index.html#bil-vente`

## Objectif

Mode Création des réservations : vente au guichet en moins de 30 secondes.

## Composition de l'écran

- Colonne gauche : Trajet, Destination (arrivée ou escale), Catégorie, Type (aller simple / aller-retour) ; Jour et plage horaire → voyages disponibles en cartes (heure, véhicule, places libres).
- Plan de salle du voyage : sièges libres, vendus, réservés, bloqués ; clic pour choisir (attribution automatique possible).
- Voyageur : téléphone (recherche du client fidèle : nom, pièce, points), nom, type et n° de pièce, civilité, date de naissance, e-mail.
- Paiement : mode (Espèces, Mobile Money, Virement, Gratuit), caisse (session ouverte requise), tarif calculé, frais de transit, avance, montant perçu → monnaie à rendre.
- Bagage optionnel (type, valeur, nombre, tarif).
- Barre basse : impression automatique, notification SMS, état de la session, places vendues / capacité, réservés, nombre de billets de la session ; « Encaisser et imprimer ».

## Règles de gestion

- Le prix vient de la Tarification (trajet, départ, destination, catégorie, type) ; transit si destination = escale.
- Siège libre obligatoire ; verrou de 2 min pendant la saisie (pas de double vente).
- Réservation sans paiement (avance < prix) limitée au nombre autorisé par voyage ; libérée X min avant départ.
- Caisse : session « Ouverte » de l'utilisateur obligatoire pour encaisser.
- Fidélité : points ajoutés au client (aller simple / aller-retour) ; cadeau quand le seuil est atteint.
- Ticket : n° selon le format du Paramétrage, QR code = n° + contrôle.

## Implémentation

- POST /api/bus/tickets/ (transaction : verrou siège, n°, ligne de session, points, SMS, impression).

### Front-end

- Route Angular `/bil/bil-vente` (ou Next.js `app/bil/bil-vente/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Plans des bus, Tarification, Voyages, Billets, Fidélité, Ma caisse
- Mène vers : Billets, Ma caisse, Tarification
