# Configuration — flux

La flotte, le réseau, les prix et les règles de la gare.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Configuration"])
  conf_parametrage["Paramétrage"]
  conf_plans["Plans des bus"]
  conf_stations["Stations"]
  conf_partenaires["Partenaires"]
  conf_vehicules["Véhicules"]
  conf_documents["Documents"]
  conf_pannes["Pannes"]
  conf_personnels["Personnels navigants"]
  conf_categories["Catégories tarifaires"]
  conf_natures["Natures des colis"]
  conf_types_colis["Types de colis et bagages"]
  conf_trajets["Trajets"]
  conf_tarifs["Tarification"]
  conf_commissions["Commissions"]
  conf_frais_route["Frais de route"]
  conf_types_operation["Types d'opération"]
  MENU --> conf_parametrage
  MENU --> conf_plans
  MENU --> conf_stations
  MENU --> conf_partenaires
  MENU --> conf_vehicules
  MENU --> conf_documents
  MENU --> conf_pannes
  MENU --> conf_personnels
  MENU --> conf_categories
  MENU --> conf_natures
  MENU --> conf_types_colis
  MENU --> conf_trajets
  MENU --> conf_tarifs
  MENU --> conf_commissions
  MENU --> conf_frais_route
  MENU --> conf_types_operation
  conf_parametrage --> tres_sessions
  conf_parametrage --> bil_fidelite
  conf_plans --> conf_vehicules
  conf_plans --> bil_vente
  conf_stations --> conf_trajets
  conf_stations --> conf_tarifs
  conf_partenaires --> conf_vehicules
  conf_partenaires --> conf_commissions
  conf_vehicules --> conf_documents
  conf_vehicules --> conf_pannes
  conf_vehicules --> voy_voyages
  conf_documents --> conf_vehicules
  conf_documents --> voy_controle
  conf_pannes --> conf_vehicules
  conf_pannes --> tres_operations
  conf_personnels --> voy_planification
  conf_personnels --> voy_voyages
  conf_categories --> conf_tarifs
  conf_natures --> col_colis
  conf_types_colis --> bag_bagages
  conf_types_colis --> col_colis
  conf_trajets --> conf_tarifs
  conf_trajets --> voy_planification
  conf_tarifs --> bil_vente
  conf_commissions --> voy_voyages
  conf_commissions --> conf_partenaires
  conf_frais_route --> voy_voyages
  conf_frais_route --> tres_operations
  conf_types_operation --> tres_operations
  tres_sessions["Journaux de vente · Trésorerie"]:::ext
  bil_fidelite["Fidélité · Billetterie"]:::ext
  bil_vente["Vente de billets · Billetterie"]:::ext
  voy_voyages["Voyages · Voyages"]:::ext
  voy_controle["Contrôle avant départ · Voyages"]:::ext
  tres_operations["Opérations · Trésorerie"]:::ext
  voy_planification["Planification · Voyages"]:::ext
  col_colis["Colis · Colisage"]:::ext
  bag_bagages["Bagages · Bagages"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Paramétrage | Menu | Journaux de vente, Fidélité |
| Plans des bus | Menu | Véhicules, Vente de billets |
| Stations | Menu | Trajets, Tarification |
| Partenaires | Commissions | Véhicules, Commissions |
| Véhicules | Plans des bus, Partenaires, Documents, Pannes | Documents, Pannes, Voyages |
| Documents | Véhicules, Contrôle avant départ | Véhicules, Contrôle avant départ |
| Pannes | Véhicules | Véhicules, Opérations |
| Personnels navigants | Menu | Planification, Voyages |
| Catégories tarifaires | Menu | Tarification |
| Natures des colis | Menu | Colis |
| Types de colis et bagages | Menu | Bagages, Colis |
| Trajets | Stations | Tarification, Planification |
| Tarification | Stations, Catégories tarifaires, Trajets, Vente de billets | Vente de billets |
| Commissions | Partenaires | Voyages, Partenaires |
| Frais de route | Menu | Voyages, Opérations |
| Types d'opération | Opérations | Opérations |

## Cycles de vie (valider / invalider)

### Véhicules

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_service
  En_service : En service
  Hors_service : Hors service
  En_service --> Hors_service : Mettre hors service
  Hors_service --> En_service : Remettre en service

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Mettre hors service | En service | **Hors service** | Saisie : Motif |
| Remettre en service | Hors service | **En service** | — |

### Pannes

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_traitée
  Non_traitée : Non traitée
  Traitée : Traitée
  Non_traitée --> Traitée : Marquer traitée
  Traitée --> Non_traitée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Marquer traitée | Non traitée | **Traitée** | — |
| Invalider | Traitée | **Non traitée** | — |
