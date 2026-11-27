# Voyages — flux

Programmer, contrôler, faire partir et clôturer les voyages.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Voyages"])
  voy_planification["Planification"]
  voy_voyages["Voyages"]
  voy_controle["Contrôle avant départ"]
  MENU --> voy_planification
  MENU --> voy_voyages
  MENU --> voy_controle
  voy_planification --> voy_voyages
  voy_voyages --> voy_controle
  voy_voyages --> bil_vente
  voy_voyages --> bil_billets
  voy_voyages --> col_expedition
  voy_voyages --> tres_operations
  voy_controle --> voy_voyages
  voy_controle --> conf_documents
  bil_vente["Vente de billets · Billetterie"]:::ext
  bil_billets["Billets · Billetterie"]:::ext
  col_expedition["Expédition · Colisage"]:::ext
  tres_operations["Opérations · Trésorerie"]:::ext
  conf_documents["Documents · Configuration"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Planification | Personnels navigants, Trajets | Voyages |
| Voyages | Tableau de bord, Véhicules, Personnels navigants, Commissions, Frais de route, Planification, Contrôle avant départ, Billets, Bagages, Expédition, Opérations | Contrôle avant départ, Vente de billets, Billets, Expédition, Opérations |
| Contrôle avant départ | Documents, Voyages | Voyages, Documents |

## Cycles de vie (valider / invalider)

### Voyages

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  En_retard : En retard
  Démarré : Démarré
  Arrivé : Arrivé
  Suspendu : Suspendu
  Annulé : Annulé
  En_retard --> En_attente : Mettre en attente
  Suspendu --> En_attente : Mettre en attente
  En_attente --> En_retard : Mettre en retard
  En_attente --> Démarré : Démarrer
  En_retard --> Démarré : Démarrer
  En_attente --> Suspendu : Suspendre
  En_retard --> Suspendu : Suspendre
  Démarré --> Suspendu : Suspendre
  Démarré --> Arrivé : Terminer (arrivé)
  En_attente --> Annulé : Annuler
  En_retard --> Annulé : Annuler
  Suspendu --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Mettre en attente | En retard, Suspendu | **En attente** | — |
| Mettre en retard | En attente | **En retard** | Saisie : Retard estimé et motif (ex. 30 min, panne) |
| Démarrer | En attente, En retard | **Démarré** | Le voyage part : la vente est fermée, les non-partants sont constatés, les frais de route sont validés. |
| Suspendre | En attente, En retard, Démarré | **Suspendu** | Saisie : Motif de la suspension |
| Terminer (arrivé) | Démarré | **Arrivé** | Le voyage est arrivé : les colis passent « En attente de réception » à destination. |
| Annuler | En attente, En retard, Suspendu | **Annulé** | Saisie : Motif de l'annulation |
