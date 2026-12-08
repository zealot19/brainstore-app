# Paramétrage — flux

Numérotation, fiscalité, stock et archivage.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Paramétrage"])
  parametrage["Paramétrage"]
  MENU --> parametrage
  parametrage --> achat_devis
  parametrage --> vente_facture
  parametrage --> stock_inventaire
  achat_devis["Devis · Achats"]:::ext
  vente_facture["Factures · Ventes"]:::ext
  stock_inventaire["Inventaire · Gestion du stock"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Paramétrage | Menu | Devis, Factures, Inventaire |

