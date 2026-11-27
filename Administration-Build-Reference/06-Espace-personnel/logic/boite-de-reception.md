# Messagerie

> Espace personnel · écran `boite-de-reception` · ancre de l'application : `index.html#perso-messagerie`

## Objectif

Client e-mail intégré + messagerie interne entre utilisateurs.

## Composition de l'écran

- Dossiers : Réception, Envoyés, Messages internes, Brouillons.
- Liste des messages (expéditeur, objet, date, pièce jointe, non lu en gras) et lecture à droite : Répondre, Répondre à tous, Transférer.
- Rédaction : Compte, À, Cc, Cci (depuis le carnet d'adresses), Objet, Pièces jointes, Message, bascule « Message interne ».

## Règles de gestion

- Message interne : destinataires = utilisateurs, sans serveur mail.
- Pièces jointes ≤ 10 Mo au total.
- Récupération IMAP toutes les 5 min ; les messages restent sur le serveur.

## Implémentation

- Models `MailMessage(account, folder, uid, from, to, cc, subject, date, seen, has_attachments)` (cache) et `InternalMessage`.

### Front-end

- Route Angular `/perso/perso-messagerie` (ou Next.js `app/perso/perso-messagerie/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Comptes e-mail, Mon profil, Carnet d'adresses
- Mène vers : Comptes e-mail, Carnet d'adresses
