# Gestion du stock — flux

Magasins, inventaire, mouvements et historique.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Gestion du stock"])
  stock_magasins["Magasins"]
  stock_inventaire["Inventaire"]
  stock_mouvements["Livraisons et retours"]
  stock_historique["Historique"]
  MENU --> stock_magasins
  MENU --> stock_inventaire
  MENU --> stock_mouvements
  MENU --> stock_historique
  stock_magasins --> stock_inventaire
  stock_inventaire --> stock_mouvements
  stock_inventaire --> stock_historique
  stock_inventaire --> art_articles
  stock_mouvements --> stock_historique
  stock_historique --> stat_stock
  art_articles["Articles · Articles"]:::ext
  stat_stock["Stock · Statistiques"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Magasins | Menu | Inventaire |
| Inventaire | Tableau de bord, Paramétrage, Articles, Emballages, Magasins, Point de vente | Livraisons et retours, Historique, Articles |
| Livraisons et retours | Inventaire, Livraisons, Retours, Livraisons, Retours | Historique |
| Historique | Inventaire, Livraisons et retours | Stock |

