# Billetterie — flux

Vendre, modifier et suivre les billets, et fidéliser les voyageurs.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Billetterie"])
  bil_vente["Vente de billets"]
  bil_billets["Billets"]
  bil_fidelite["Fidélité"]
  MENU --> bil_vente
  MENU --> bil_billets
  MENU --> bil_fidelite
  bil_vente --> bil_billets
  bil_vente --> tres_caisse
  bil_vente --> conf_tarifs
  bil_billets --> bil_vente
  bil_billets --> tres_operations
  bil_billets --> voy_voyages
  bil_fidelite --> bil_vente
  tres_caisse["Ma caisse · Trésorerie"]:::ext
  conf_tarifs["Tarification · Configuration"]:::ext
  tres_operations["Opérations · Trésorerie"]:::ext
  voy_voyages["Voyages · Voyages"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Vente de billets | Tableau de bord, Plans des bus, Tarification, Voyages, Billets, Fidélité, Ma caisse | Billets, Ma caisse, Tarification |
| Billets | Voyages, Vente de billets | Vente de billets, Opérations, Voyages |
| Fidélité | Paramétrage | Vente de billets |

## Cycles de vie (valider / invalider)

### Billets

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Réservé
  Réservé : Réservé
  Payé : Payé
  Embarqué : Embarqué
  Non_partant : Non-partant
  Annulé : Annulé
  Remboursé : Remboursé
  Réservé --> Payé : Encaisser le solde
  Payé --> Embarqué : Embarquer
  Payé --> Non_partant : Déclarer non-partant
  Réservé --> Non_partant : Déclarer non-partant
  Réservé --> Annulé : Annuler le billet
  Payé --> Annulé : Annuler le billet
  Non_partant --> Annulé : Annuler le billet
  Annulé --> Remboursé : Rembourser

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Encaisser le solde | Réservé | **Payé** | — |
| Embarquer | Payé | **Embarqué** | — |
| Déclarer non-partant | Payé, Réservé | **Non-partant** | — |
| Annuler le billet | Réservé, Payé, Non-partant | **Annulé** | Choix : Motif |
| Rembourser | Annulé | **Remboursé** | Un remboursement est décaissé sur votre caisse (Trésorerie › Remboursements). |
