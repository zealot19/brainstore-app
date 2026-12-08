# Opérations diverses — flux

Dépenses, recettes, transferts et opérations sur comptes de tiers.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Opérations diverses"])
  od_depenses["Dépenses"]
  od_recettes["Recettes"]
  od_transferts["Transferts"]
  od_clients["Opérations clients"]
  od_fournisseurs["Opérations fournisseurs"]
  od_configuration["Configuration des opérations"]
  MENU --> od_depenses
  MENU --> od_recettes
  MENU --> od_transferts
  MENU --> od_clients
  MENU --> od_fournisseurs
  MENU --> od_configuration
  od_depenses --> od_configuration
  od_depenses --> stat_od
  od_recettes --> od_configuration
  od_recettes --> stat_od
  od_transferts --> tres_banques
  od_transferts --> tres_caisses
  od_clients --> od_configuration
  od_clients --> stat_od
  od_fournisseurs --> od_configuration
  od_fournisseurs --> stat_od
  od_configuration --> od_depenses
  od_configuration --> od_recettes
  stat_od["Opérations diverses · Statistiques"]:::ext
  tres_banques["Banques · Trésorerie"]:::ext
  tres_caisses["Caisses · Trésorerie"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Dépenses | Configuration des opérations | Configuration des opérations, Opérations diverses |
| Recettes | Configuration des opérations | Configuration des opérations, Opérations diverses |
| Transferts | Banques | Banques, Caisses |
| Opérations clients | Menu | Configuration des opérations, Opérations diverses |
| Opérations fournisseurs | Menu | Configuration des opérations, Opérations diverses |
| Configuration des opérations | Dépenses, Recettes, Opérations clients, Opérations fournisseurs | Dépenses, Recettes |

## Cycles de vie (valider / invalider)

### Dépenses

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Invalidée : Invalidée
  Brouillon --> Validée : Valider
  Validée --> Invalidée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Invalidée** | Saisie : Motif de l'invalidation |

### Recettes

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Invalidée : Invalidée
  Brouillon --> Validée : Valider
  Validée --> Invalidée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Invalidée** | Saisie : Motif de l'invalidation |

### Transferts

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Invalidée : Invalidée
  Brouillon --> Validée : Valider
  Validée --> Invalidée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Invalidée** | Saisie : Motif de l'invalidation |

### Opérations clients

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Invalidée : Invalidée
  Brouillon --> Validée : Valider
  Validée --> Invalidée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Invalidée** | Saisie : Motif de l'invalidation |

### Opérations fournisseurs

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Invalidée : Invalidée
  Brouillon --> Validée : Valider
  Validée --> Invalidée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Invalidée** | Saisie : Motif de l'invalidation |
