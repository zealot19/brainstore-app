# Tableau de bord — flux

Les départs du jour, le remplissage et l'activité de la gare.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Tableau de bord"])
  tableau_de_bord["Tableau de bord"]
  MENU --> tableau_de_bord
  tableau_de_bord --> voy_voyages
  tableau_de_bord --> bil_vente
  tableau_de_bord --> col_colis
  tableau_de_bord --> tres_caisse
  voy_voyages["Voyages · Voyages"]:::ext
  bil_vente["Vente de billets · Billetterie"]:::ext
  col_colis["Colis · Colisage"]:::ext
  tres_caisse["Ma caisse · Trésorerie"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Tableau de bord | Menu | Voyages, Vente de billets, Colis, Ma caisse |

