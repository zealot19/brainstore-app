# Règlements — flux

Encaissements clients et décaissements fournisseurs.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Règlements"])
  regl_vente["Règlements clients"]
  regl_achat["Règlements fournisseurs"]
  MENU --> regl_vente
  MENU --> regl_achat
  regl_vente --> vente_facture
  regl_vente --> tres_banques
  regl_achat --> achat_facture
  regl_achat --> tres_banques
  vente_facture["Factures · Ventes"]:::ext
  tres_banques["Banques · Trésorerie"]:::ext
  achat_facture["Factures · Achats"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Règlements clients | Tableau de bord, Clients, Banques, Caisses, Factures, Factures définitives | Factures, Banques |
| Règlements fournisseurs | Fournisseurs, Factures | Factures, Banques |

## Cycles de vie (valider / invalider)

### Règlements clients

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_portefeuille
  En_portefeuille : En portefeuille
  Remis_à_l_encaissement : Remis à l'encaissement
  Encaissé : Encaissé
  Annulé : Annulé
  En_portefeuille --> Remis_à_l_encaissement : Remettre à l'encaissement
  En_portefeuille --> Encaissé : Encaisser
  Remis_à_l_encaissement --> Encaissé : Encaisser
  En_portefeuille --> Annulé : Invalider
  Remis_à_l_encaissement --> Annulé : Invalider
  Encaissé --> Annulé : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Remettre à l'encaissement | En portefeuille | **Remis à l'encaissement** | — |
| Encaisser | En portefeuille, Remis à l'encaissement | **Encaissé** | — |
| Invalider | En portefeuille, Remis à l'encaissement, Encaissé | **Annulé** | Saisie : Motif |

### Règlements fournisseurs

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_portefeuille
  En_portefeuille : En portefeuille
  Remis_à_l_encaissement : Remis à l'encaissement
  Encaissé : Encaissé
  Annulé : Annulé
  En_portefeuille --> Remis_à_l_encaissement : Remettre à l'encaissement
  En_portefeuille --> Encaissé : Encaisser
  Remis_à_l_encaissement --> Encaissé : Encaisser
  En_portefeuille --> Annulé : Invalider
  Remis_à_l_encaissement --> Annulé : Invalider
  Encaissé --> Annulé : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Remettre à l'encaissement | En portefeuille | **Remis à l'encaissement** | — |
| Encaisser | En portefeuille, Remis à l'encaissement | **Encaissé** | — |
| Invalider | En portefeuille, Remis à l'encaissement, Encaissé | **Annulé** | Saisie : Motif |
