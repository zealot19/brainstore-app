# Point de vente — flux

La vente au comptoir en quelques secondes.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Point de vente"])
  pdv_comptoir["Point de vente"]
  MENU --> pdv_comptoir
  pdv_comptoir --> vente_facture
  pdv_comptoir --> tres_caisses
  pdv_comptoir --> stock_inventaire
  vente_facture["Factures · Ventes"]:::ext
  tres_caisses["Caisses · Trésorerie"]:::ext
  stock_inventaire["Inventaire · Gestion du stock"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Point de vente | Caisses, Promotions et soldes, Articles | Factures, Caisses, Inventaire |

