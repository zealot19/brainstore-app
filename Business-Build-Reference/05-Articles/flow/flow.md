# Articles — flux

Catalogue : familles, unités, promotions, articles et emballages.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Articles"])
  art_familles["Familles"]
  art_unites["Unités"]
  art_promos["Promotions et soldes"]
  art_articles["Articles"]
  art_emballages["Emballages"]
  MENU --> art_familles
  MENU --> art_unites
  MENU --> art_promos
  MENU --> art_articles
  MENU --> art_emballages
  art_familles --> art_articles
  art_unites --> art_articles
  art_promos --> art_articles
  art_promos --> pdv_comptoir
  art_articles --> stock_inventaire
  art_articles --> vente_facture
  art_articles --> pdv_comptoir
  art_emballages --> stock_inventaire
  art_emballages --> vente_facture
  pdv_comptoir["Point de vente · Point de vente"]:::ext
  stock_inventaire["Inventaire · Gestion du stock"]:::ext
  vente_facture["Factures · Ventes"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Familles | Menu | Articles |
| Unités | Menu | Articles |
| Promotions et soldes | Menu | Articles, Point de vente |
| Articles | Familles, Unités, Promotions et soldes, Inventaire | Inventaire, Factures, Point de vente |
| Emballages | Menu | Inventaire, Factures |

