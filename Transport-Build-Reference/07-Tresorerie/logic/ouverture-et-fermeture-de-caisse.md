# Ma caisse

> Trésorerie · écran `ouverture-et-fermeture-de-caisse` · ancre de l'application : `index.html#tres-caisse`

## Objectif

Ouverture / Fermeture de l'existant, en un seul écran pour le caissier.

## Composition de l'écran

- Choix de la caisse (celles dont l'utilisateur est gestionnaire).
- Caisse fermée : fond de caisse puis « Ouvrir la session » (ticket d'ouverture).
- Caisse ouverte : tuiles Encaissé billets / bagages / colis, Dépenses, Solde théorique, nombre de tickets ; liste des tickets de la session.
- Fermer : billetage (10 000, 5 000, 2 000, 1 000, 500 billets ; 500, 100, 50, 25 pièces ; bons de caisse, devises, monnaie électronique, autres) → solde réel, écart (excédent / manquant), trésorerie de destination des fonds, observation → ticket de fermeture.

## Règles de gestion

- Une session ouverte par caisse ; un caissier ne peut avoir qu'une session ouverte.
- Solde théorique = fond + encaissements − dépenses − remboursements de la session.
- Écart = solde réel − théorique ; au-delà du toléré ⇒ demande d'explication automatique ; opération Excédent / Manquant comptabilisée.
- Après fermeture, transfert des fonds vers la trésorerie choisie (ou report sur la session suivante).
- Caisse bloquée si trop de demandes d'explication en attente.

## Implémentation

- Model `CashSession(number, cash_desk, cashier, opened_at, opening_float, closed_at, closed_balance_theoretical, counted JSONB, counted_total, gap, status, transfer_to)`.

### Front-end

- Route Angular `/tres/tres-caisse` (ou Next.js `app/tres/tres-caisse/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Tableau de bord, Vente de billets, Journaux de vente, Opérations, Caisses et banques
- Mène vers : Journaux de vente, Demandes d'explication, Vente de billets
