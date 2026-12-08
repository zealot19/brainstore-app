# Point de vente

> Point de vente · écran `vente-au-comptoir` · ancre de l'application : `index.html#pdv-comptoir`

## Objectif

Point de vente de l'existant (Client, Date, Caisse, Type de règlement Comptant / Partiel / Crédit, Montant perçu, Livraison, Transport ; Liste des ventes ; Valider, Fermer ; raccourcis Alt+L, Alt+P, Alt+V, Alt+M, Alt+N).

## Composition de l'écran

- Catalogue en tuiles (recherche, familles) avec prix et stock.
- Panier : quantité, prix (gamme de prix et promotion appliquées), remise.
- Client (comptoir par défaut), caisse, règlement Comptant / Partiel / Crédit, montant perçu → monnaie, livraison Oui / Non, transport.
- Encaisser : facture de vente + règlement + sortie de stock « Vente comptoir » ; ticket imprimé.
- Liste des ventes du jour ; « Fermer » la journée de la caisse (récapitulatif).

## Règles de gestion

- Caisse ouverte et autorisée « Ventes ».
- Comptant : montant perçu ≥ total ; Partiel : avance > 0 ; Crédit : client identifié, seuil d'endettement respecté.
- Stock disponible obligatoire pour les articles stockés (sauf paramètre).
- Raccourcis : Alt+N nouvelle vente, Alt+V encaisser, Alt+P imprimer, Alt+L liste.

## Implémentation

- POST /api/biz/pos/sales (transaction : facture, lignes, règlement, mouvements de stock, ticket).

### Front-end

- Route Django `/pdv/pdv-comptoir/` (templates) ou Next.js `app/pdv/pdv-comptoir/page.tsx`.
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Caisses, Promotions et soldes, Articles
- Mène vers : Factures, Caisses, Inventaire
