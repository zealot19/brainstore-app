# Compte SMS

> Communication · écran `credit-sms` · ancre de l'application : `index.html#com-comptes`

## Objectif

Comptes SMS de l'existant (Recharger le compte).

## Composition de l'écran

- Solde, consommation du mois, historique des recharges (date, ancien solde, montant, nouveau solde) ; « Recharger ».

## Règles de gestion

- Recharge > 0 ; solde décrémenté à chaque SMS envoyé (segments × coefficient).

## Implémentation

- Model `SmsAccount(provider, sender_id, balance)` + `SmsTopUp(account, at, before, amount, after)`.

### Front-end

- Route Angular `/com/com-comptes` (ou Next.js `app/com/com-comptes/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Envoi de SMS
