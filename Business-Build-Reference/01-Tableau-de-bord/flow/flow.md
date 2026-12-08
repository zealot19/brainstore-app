# Tableau de bord — flux

Chiffre d'affaires, soldes, échéanciers, taxes et stock.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Tableau de bord"])
  tableau_de_bord["Tableau de bord"]
  MENU --> tableau_de_bord
  tableau_de_bord --> vente_facture
  tableau_de_bord --> achat_facture
  tableau_de_bord --> regl_vente
  tableau_de_bord --> stock_inventaire
  vente_facture["Factures · Ventes"]:::ext
  achat_facture["Factures · Achats"]:::ext
  regl_vente["Règlements clients · Règlements"]:::ext
  stock_inventaire["Inventaire · Gestion du stock"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Tableau de bord | Menu | Factures, Factures, Règlements clients, Inventaire |

