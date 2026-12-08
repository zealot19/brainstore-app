# Trésorerie — flux

Banques, Mobile Money et caisses.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Trésorerie"])
  tres_banques["Banques"]
  tres_caisses["Caisses"]
  MENU --> tres_banques
  MENU --> tres_caisses
  tres_banques --> regl_vente
  tres_banques --> od_transferts
  tres_caisses --> pdv_comptoir
  tres_caisses --> regl_vente
  regl_vente["Règlements clients · Règlements"]:::ext
  od_transferts["Transferts · Opérations diverses"]:::ext
  pdv_comptoir["Point de vente · Point de vente"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Banques | Transferts, Règlements clients, Règlements fournisseurs | Règlements clients, Transferts |
| Caisses | Point de vente, Transferts | Point de vente, Règlements clients |

## Cycles de vie (valider / invalider)

### Caisses

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Ouverte
  Ouverte : Ouverte
  Fermée : Fermée
  Ouverte --> Fermée : Fermer la caisse
  Fermée --> Ouverte : Ouvrir la caisse

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Fermer la caisse | Ouverte | **Fermée** | — |
| Ouvrir la caisse | Fermée | **Ouverte** | — |
