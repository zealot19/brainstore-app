# Trésorerie — flux

Caisses, sessions de vente, dépenses, recettes et transferts.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Trésorerie"])
  tres_caisse["Ma caisse"]
  tres_sessions["Journaux de vente"]
  tres_demandes["Demandes d'explication"]
  tres_operations["Opérations"]
  tres_caisses["Caisses et banques"]
  tres_banques["Banques"]
  MENU --> tres_caisse
  MENU --> tres_sessions
  MENU --> tres_demandes
  MENU --> tres_operations
  MENU --> tres_caisses
  MENU --> tres_banques
  tres_caisse --> tres_sessions
  tres_caisse --> tres_demandes
  tres_caisse --> bil_vente
  tres_sessions --> tres_caisse
  tres_sessions --> tres_demandes
  tres_demandes --> tres_sessions
  tres_operations --> conf_types_operation
  tres_operations --> tres_caisse
  tres_operations --> voy_voyages
  tres_caisses --> tres_caisse
  tres_caisses --> tres_banques
  tres_banques --> tres_operations
  bil_vente["Vente de billets · Billetterie"]:::ext
  conf_types_operation["Types d'opération · Configuration"]:::ext
  voy_voyages["Voyages · Voyages"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Ma caisse | Tableau de bord, Vente de billets, Journaux de vente, Opérations, Caisses et banques | Journaux de vente, Demandes d'explication, Vente de billets |
| Journaux de vente | Paramétrage, Ma caisse, Demandes d'explication | Ma caisse, Demandes d'explication |
| Demandes d'explication | Ma caisse, Journaux de vente | Journaux de vente |
| Opérations | Pannes, Frais de route, Types d'opération, Voyages, Billets, Banques | Types d'opération, Ma caisse, Voyages |
| Caisses et banques | Menu | Ma caisse, Banques |
| Banques | Caisses et banques | Opérations |

## Cycles de vie (valider / invalider)

### Journaux de vente

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Ouverte
  Ouverte : Ouverte
  Fermée : Fermée
  Clôturée : Clôturée
  Fermée --> Clôturée : Clôturer (contrôle)
  Fermée --> Ouverte : Rouvrir
  Clôturée --> Ouverte : Rouvrir

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Clôturer (contrôle) | Fermée | **Clôturée** | La session est contrôlée par le chef de caisse et devient non modifiable. |
| Rouvrir | Fermée, Clôturée | **Ouverte** | Saisie : Motif de la réouverture |

### Demandes d'explication

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  Répondue : Répondue
  Classée : Classée
  En_attente --> Répondue : Enregistrer la réponse
  Répondue --> Classée : Classer
  Répondue --> En_attente : Invalider
  Classée --> En_attente : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Enregistrer la réponse | En attente | **Répondue** | Saisie : Réponse du caissier |
| Classer | Répondue | **Classée** | — |
| Invalider | Répondue, Classée | **En attente** | — |

### Opérations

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
| Valider | Brouillon | **Validée** | L'opération est imputée à la trésorerie et transmise à G-Accounting. |
| Invalider | Validée | **Invalidée** | Saisie : Motif de l'invalidation |
