# Statistique — flux

Les états d'activité, financiers et fiscaux.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Statistique"])
  stat_voyages["Voyages"]
  stat_reservations["Billets"]
  stat_bagages["Bagages"]
  stat_colis["Colisage"]
  stat_recettes["Recettes"]
  stat_depenses["Dépenses"]
  stat_flux["Flux de trésorerie"]
  stat_sessions["Journaux de vente"]
  stat_recap["État récapitulatif"]
  stat_analyse["Analyse financière"]
  stat_fiscal["État fiscal"]
  MENU --> stat_voyages
  MENU --> stat_reservations
  MENU --> stat_bagages
  MENU --> stat_colis
  MENU --> stat_recettes
  MENU --> stat_depenses
  MENU --> stat_flux
  MENU --> stat_sessions
  MENU --> stat_recap
  MENU --> stat_analyse
  MENU --> stat_fiscal
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Voyages | Menu | — |
| Billets | Menu | — |
| Bagages | Menu | — |
| Colisage | Menu | — |
| Recettes | Menu | — |
| Dépenses | Menu | — |
| Flux de trésorerie | Menu | — |
| Journaux de vente | Menu | — |
| État récapitulatif | Menu | — |
| Analyse financière | Menu | — |
| État fiscal | Menu | — |

