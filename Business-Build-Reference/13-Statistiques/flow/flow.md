# Statistiques — flux

Relevés, états et analyses.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Statistiques"])
  stat_partenaires["Partenaires"]
  stat_tresorerie["Trésorerie"]
  stat_articles["Articles"]
  stat_stock["Stock"]
  stat_achats["Achats"]
  stat_ventes["Ventes"]
  stat_reglements["Règlements"]
  stat_od["Opérations diverses"]
  MENU --> stat_partenaires
  MENU --> stat_tresorerie
  MENU --> stat_articles
  MENU --> stat_stock
  MENU --> stat_achats
  MENU --> stat_ventes
  MENU --> stat_reglements
  MENU --> stat_od
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Partenaires | Clients, Commerciaux | — |
| Trésorerie | Menu | — |
| Articles | Menu | — |
| Stock | Historique | — |
| Achats | Menu | — |
| Ventes | Menu | — |
| Règlements | Menu | — |
| Opérations diverses | Dépenses, Recettes, Opérations clients, Opérations fournisseurs | — |

