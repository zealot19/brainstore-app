# Tableau de bord

> Tableau de bord · écran `pilotage-commercial` · ancre de l'application : `index.html#tableau-de-bord`

## Objectif

Accueil du module commercial.

## Composition de l'écran

- Tuiles : CA de l'année, factures non réglées clients, dettes fournisseurs, trésorerie, valeur du stock, articles en alerte.
- Chiffre d'affaires mensuel (année en cours et précédente).
- Soldes des comptes : banques, caisses, clients, fournisseurs.
- Échéanciers clients et fournisseurs : 0-30, 31-60, 61-90, 91+ jours et échu.
- Impôts et taxes (achats / ventes) : TVA, précompte, droit d'accise, acompte IS.
- Réductions accordées : remises, rabais, escomptes.
- Articles sous le seuil d'alerte, factures échues.

## Règles de gestion

- CA = Σ HT des factures de vente non annulées − avoirs.
- Échéance = date de facture + délai de paiement du tiers.

## Implémentation

- GET /api/biz/dashboard/?year= ; cache 60 s.

### Front-end

- Route Django `/dash/tableau-de-bord/` (templates) ou Next.js `app/dash/tableau-de-bord/page.tsx`.
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Factures, Factures, Règlements clients, Inventaire
