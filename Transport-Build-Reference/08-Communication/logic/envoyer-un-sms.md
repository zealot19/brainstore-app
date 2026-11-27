# Envoi de SMS

> Communication · écran `envoyer-un-sms` · ancre de l'application : `index.html#com-envoi`

## Objectif

Envoi SMS de l'existant.

## Composition de l'écran

- Compte d'envoi et solde ; destinataires : liste de diffusion ou contact (nom, téléphone).
- SMS prédéfini (insère le modèle), message avec variables ({client}, {ticket}…), compteur de caractères et de SMS (160 / 153 par segment), coût total.
- Envoyer ⇒ ajout à l'historique.

## Règles de gestion

- Solde ≥ nombre de SMS × coefficient.
- Numéros normalisés +237 ; doublons supprimés ; opt-out respecté.
- Envoi par l'agrégateur SMS (API) en file d'attente.

## Implémentation

- POST /api/bus/sms/send {account, list?|contacts[], template?, message} → campagne.

### Front-end

- Route Angular `/com/com-envoi` (ou Next.js `app/com/com-envoi/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Historique SMS, SMS prédéfinis, Listes de diffusion, Compte SMS
- Mène vers : SMS prédéfinis, Listes de diffusion, Historique SMS
