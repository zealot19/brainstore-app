# Abonnements — flux

Contrats récurrents et facturation périodique.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Abonnements"])
  abo_contrats["Contrats d'abonnement"]
  abo_temporaires["Factures temporaires"]
  abo_definitives["Factures définitives"]
  MENU --> abo_contrats
  MENU --> abo_temporaires
  MENU --> abo_definitives
  abo_contrats --> abo_temporaires
  abo_contrats --> abo_definitives
  abo_temporaires --> abo_definitives
  abo_definitives --> regl_vente
  regl_vente["Règlements clients · Règlements"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Contrats d'abonnement | Menu | Factures temporaires, Factures définitives |
| Factures temporaires | Contrats d'abonnement | Factures définitives |
| Factures définitives | Contrats d'abonnement, Factures temporaires | Règlements clients |

## Cycles de vie (valider / invalider)

### Contrats d'abonnement

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_cours
  En_cours : En cours
  Suspendu : Suspendu
  Terminé : Terminé
  En_cours --> Suspendu : Suspendre
  Suspendu --> En_cours : Reprendre
  En_cours --> Terminé : Terminer le contrat
  Suspendu --> Terminé : Terminer le contrat

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Suspendre | En cours | **Suspendu** | Saisie : Motif de la suspension (date = aujourd'hui) |
| Reprendre | Suspendu | **En cours** | Saisie : Motif de la reprise |
| Terminer le contrat | En cours, Suspendu | **Terminé** | Saisie : Motif de l'arrêt |

### Factures temporaires

```mermaid
stateDiagram-v2
  direction LR
  [*] --> À_valider
  À_valider : À valider
  Définitive : Définitive
  À_valider --> Définitive : Rendre définitive

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Rendre définitive | À valider | **Définitive** | — |
