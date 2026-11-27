# Client de messagerie — flux

Les serveurs et comptes e-mail utilisés par l'ERP.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Client de messagerie"])
  mail_serveurs["Serveurs"]
  mail_comptes["Comptes e-mail"]
  MENU --> mail_serveurs
  MENU --> mail_comptes
  mail_serveurs --> mail_comptes
  mail_comptes --> mail_serveurs
  mail_comptes --> perso_messagerie
  mail_comptes --> sec_utilisateurs
  perso_messagerie["Messagerie · Espace personnel"]:::ext
  sec_utilisateurs["Utilisateurs · Sécurité"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Serveurs | Comptes e-mail | Comptes e-mail |
| Comptes e-mail | Utilisateurs, Serveurs, Messagerie | Serveurs, Messagerie, Utilisateurs |

## Cycles de vie (valider / invalider)

### Comptes e-mail

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Actif
  Actif : Actif
  Inactif : Inactif
  Actif --> Inactif : Désactiver
  Inactif --> Actif : Activer

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Désactiver | Actif | **Inactif** | — |
| Activer | Inactif | **Actif** | — |
