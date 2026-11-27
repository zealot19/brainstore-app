# Bagages — flux

Enregistrer les bagages en soute et les remettre à l'arrivée.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Bagages"])
  bag_bagages["Bagages"]
  bag_retrait["Retrait des bagages"]
  MENU --> bag_bagages
  MENU --> bag_retrait
  bag_bagages --> bag_retrait
  bag_bagages --> voy_voyages
  bag_retrait --> bag_bagages
  voy_voyages["Voyages · Voyages"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Bagages | Types de colis et bagages, Retrait des bagages | Retrait des bagages, Voyages |
| Retrait des bagages | Bagages | Bagages |

## Cycles de vie (valider / invalider)

### Bagages

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Enregistré
  Enregistré : Enregistré
  Chargé : Chargé
  Arrivé : Arrivé
  Retiré : Retiré
  Annulé : Annulé
  Enregistré --> Chargé : Charger
  Chargé --> Arrivé : Marquer arrivé
  Arrivé --> Retiré : Remettre au voyageur
  Enregistré --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Charger | Enregistré | **Chargé** | — |
| Marquer arrivé | Chargé | **Arrivé** | — |
| Remettre au voyageur | Arrivé | **Retiré** | Saisie : N° de pièce de la personne qui retire |
| Annuler | Enregistré | **Annulé** | Le montant est remboursé (Trésorerie › Remboursements). |
