# Espace personnel — flux

Profil, messagerie, calendrier et carnet d'adresses de l'utilisateur connecté.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Espace personnel"])
  perso_profil["Mon profil"]
  perso_messagerie["Messagerie"]
  perso_calendrier["Calendrier"]
  perso_contacts["Carnet d'adresses"]
  MENU --> perso_profil
  MENU --> perso_messagerie
  MENU --> perso_calendrier
  MENU --> perso_contacts
  perso_profil --> perso_messagerie
  perso_profil --> perso_calendrier
  perso_profil --> perso_contacts
  perso_messagerie --> mail_comptes
  perso_messagerie --> perso_contacts
  perso_calendrier --> perso_profil
  perso_contacts --> perso_messagerie
  mail_comptes["Comptes e-mail · Client de messagerie"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Mon profil | Calendrier | Messagerie, Calendrier, Carnet d'adresses |
| Messagerie | Comptes e-mail, Mon profil, Carnet d'adresses | Comptes e-mail, Carnet d'adresses |
| Calendrier | Mon profil | Mon profil |
| Carnet d'adresses | Mon profil, Messagerie | Messagerie |

