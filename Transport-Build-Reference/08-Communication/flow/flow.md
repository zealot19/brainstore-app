# Communication — flux

Les SMS aux voyageurs, expéditeurs et équipages.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Communication"])
  com_envoi["Envoi de SMS"]
  com_historique["Historique SMS"]
  com_predefinis["SMS prédéfinis"]
  com_listes["Listes de diffusion"]
  com_comptes["Compte SMS"]
  MENU --> com_envoi
  MENU --> com_historique
  MENU --> com_predefinis
  MENU --> com_listes
  MENU --> com_comptes
  com_envoi --> com_predefinis
  com_envoi --> com_listes
  com_envoi --> com_historique
  com_historique --> com_envoi
  com_predefinis --> com_envoi
  com_listes --> com_envoi
  com_comptes --> com_envoi
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Envoi de SMS | Historique SMS, SMS prédéfinis, Listes de diffusion, Compte SMS | SMS prédéfinis, Listes de diffusion, Historique SMS |
| Historique SMS | Envoi de SMS | Envoi de SMS |
| SMS prédéfinis | Envoi de SMS | Envoi de SMS |
| Listes de diffusion | Envoi de SMS | Envoi de SMS |
| Compte SMS | Menu | Envoi de SMS |

## Cycles de vie (valider / invalider)

### Historique SMS

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Envoyé
  Envoyé : Envoyé
  En_file : En file
  Échec : Échec
  Échec --> En_file : Renvoyer

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Renvoyer | Échec | **En file** | — |
