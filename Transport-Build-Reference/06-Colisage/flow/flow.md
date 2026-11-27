# Colisage — flux

Le courrier et les colis : de l'enregistrement à la livraison.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Colisage"])
  col_colis["Colis"]
  col_expedition["Expédition"]
  col_reception["Réception"]
  col_livraison["Livraison"]
  MENU --> col_colis
  MENU --> col_expedition
  MENU --> col_reception
  MENU --> col_livraison
  col_colis --> col_expedition
  col_colis --> col_reception
  col_colis --> col_livraison
  col_expedition --> col_colis
  col_expedition --> col_reception
  col_expedition --> voy_voyages
  col_reception --> col_livraison
  col_reception --> col_colis
  col_livraison --> col_colis
  voy_voyages["Voyages · Voyages"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Colis | Tableau de bord, Natures des colis, Types de colis et bagages, Expédition, Réception, Livraison | Expédition, Réception, Livraison |
| Expédition | Voyages, Colis | Colis, Réception, Voyages |
| Réception | Colis, Expédition | Livraison, Colis |
| Livraison | Colis, Réception | Colis |

## Cycles de vie (valider / invalider)

### Colis

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Enregistré
  Enregistré : Enregistré
  Expédié : Expédié
  Reçu : Reçu
  Livré : Livré
  Annulé : Annulé
  Perdu : Perdu
  Endommagé : Endommagé
  Enregistré --> Annulé : Annuler
  Expédié --> Perdu : Déclarer perdu
  Reçu --> Perdu : Déclarer perdu
  Reçu --> Endommagé : Déclarer endommagé

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Annuler | Enregistré | **Annulé** | Le montant est remboursé à l'expéditeur. |
| Déclarer perdu | Expédié, Reçu | **Perdu** | Saisie : Constat |
| Déclarer endommagé | Reçu | **Endommagé** | Saisie : Constat |
