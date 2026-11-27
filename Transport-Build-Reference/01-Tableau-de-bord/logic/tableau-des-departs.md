# Tableau de bord

> Tableau de bord · écran `tableau-des-departs` · ancre de l'application : `index.html#tableau-de-bord`

## Objectif

Écran d'accueil de la gare : un tableau des départs façon aéroport et les indicateurs du jour.

## Composition de l'écran

- Tuiles : Voyages du jour, Passagers, Taux de remplissage, Recette du jour (billets + bagages + colis), Colis en transit, Caisses ouvertes.
- Tableau des départs : heure, voyage, destination, catégorie, véhicule, places vendues / capacité (barre), statut ; clic = détail du voyage.
- Graphiques : recette billetterie par mois (année en cours vs précédente) ; répartition par trajet.
- Alertes : documents de véhicules expirés ou proches, pannes non traitées, sessions avec écart, colis non retirés > 7 jours.

## Règles de gestion

- Remplissage = places vendues / places mises en vente.
- Recette du jour = Σ montants encaissés (sessions du jour) hors annulations remboursées.

## Implémentation

- GET /api/bus/dashboard/?date= ; cache 1 min ; WebSocket optionnel pour le tableau des départs.

### Front-end

- Route Angular `/dash/tableau-de-bord` (ou Next.js `app/dash/tableau-de-bord/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Voyages, Vente de billets, Colis, Ma caisse
