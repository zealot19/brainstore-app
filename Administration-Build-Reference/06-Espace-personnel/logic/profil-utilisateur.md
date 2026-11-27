# Mon profil

> Espace personnel · écran `profil-utilisateur` · ancre de l'application : `index.html#perso-profil`

## Objectif

Page personnelle de l'utilisateur connecté (en-tête « Profil »).

## Composition de l'écran

- Carte identité (identifiant, matricule, fonction, agence, profils).
- Compteurs : e-mails non lus, tâches en attente, contacts.
- Préférences : langue, module ouvert à la connexion, thème.
- Signature e-mail (texte riche).
- Changer le mot de passe (ancien, nouveau, confirmation, indicateur de robustesse).
- Sessions ouvertes avec « Fermer les autres sessions ».

## Règles de gestion

- Nouveau mot de passe ≠ 5 derniers ; respecte la longueur minimale.
- Changer le mot de passe ferme les autres sessions.

## Implémentation

- GET/PATCH /api/me/ ; POST /api/me/password/ ; GET/DELETE /api/me/sessions/.

### Front-end

- Route Angular `/perso/perso-profil` (ou Next.js `app/perso/perso-profil/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Calendrier
- Mène vers : Messagerie, Calendrier, Carnet d'adresses
