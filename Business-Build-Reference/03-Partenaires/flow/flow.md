# Partenaires — flux

Clients, fournisseurs et commerciaux.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Partenaires"])
  part_clients["Clients"]
  part_fournisseurs["Fournisseurs"]
  part_commerciaux["Commerciaux"]
  MENU --> part_clients
  MENU --> part_fournisseurs
  MENU --> part_commerciaux
  part_clients --> vente_devis
  part_clients --> vente_facture
  part_clients --> regl_vente
  part_clients --> stat_partenaires
  part_fournisseurs --> achat_demande
  part_fournisseurs --> achat_facture
  part_fournisseurs --> regl_achat
  part_commerciaux --> part_clients
  part_commerciaux --> stat_partenaires
  vente_devis["Devis · Ventes"]:::ext
  vente_facture["Factures · Ventes"]:::ext
  regl_vente["Règlements clients · Règlements"]:::ext
  stat_partenaires["Partenaires · Statistiques"]:::ext
  achat_demande["Demandes de prix · Achats"]:::ext
  achat_facture["Factures · Achats"]:::ext
  regl_achat["Règlements fournisseurs · Règlements"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Clients | Commerciaux | Devis, Factures, Règlements clients, Partenaires |
| Fournisseurs | Menu | Demandes de prix, Factures, Règlements fournisseurs |
| Commerciaux | Menu | Clients, Partenaires |

