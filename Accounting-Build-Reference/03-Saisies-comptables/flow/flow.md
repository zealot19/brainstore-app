# Saisies comptables — flux

Les écritures, saisies à la main ou importées des autres modules.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Saisies comptables"])
  saisie_operations["Opérations"]
  saisie_transactions["Transactions"]
  MENU --> saisie_operations
  MENU --> saisie_transactions
  saisie_operations --> conf_modeles
  saisie_operations --> conf_journaux
  saisie_operations --> etat_journal
  saisie_operations --> etat_grand_livre
  saisie_transactions --> saisie_operations
  conf_modeles["Modèles de saisie · Configurations"]:::ext
  conf_journaux["Journaux comptables · Configurations"]:::ext
  etat_journal["Journal · États comptables"]:::ext
  etat_grand_livre["Grand livre · États comptables"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Opérations | Tableau de bord, Paramétrage, Plan comptable, Modèles de saisie, Journaux comptables, Transactions, Relevé de compte, Journal, Grand livre, Balance, Bilan, Compte de résultat | Modèles de saisie, Journaux comptables, Journal, Grand livre |
| Transactions | Tableau de bord | Opérations |

## Cycles de vie (valider / invalider)

### Opérations

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Brouillon --> Validée : Valider
  Validée --> Brouillon : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Brouillon** | Saisie : Motif de l'invalidation |

### Transactions

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_validée
  Non_validée : Non validée
  Validée : Validée
  Non_validée --> Validée : Valider
  Validée --> Non_validée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Non validée | **Validée** | Toutes les écritures équilibrées de la transaction sont validées. |
| Invalider | Validée | **Non validée** | Saisie : Motif |
