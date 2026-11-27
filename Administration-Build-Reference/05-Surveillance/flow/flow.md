# Surveillance — flux

Tracer chaque action, la répliquer entre sites, et l'auditer.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Surveillance"])
  surv_declencheurs["Déclencheurs"]
  surv_historique["Historique"]
  surv_replication["Réplication"]
  MENU --> surv_declencheurs
  MENU --> surv_historique
  MENU --> surv_replication
  surv_declencheurs --> surv_historique
  surv_declencheurs --> surv_replication
  surv_historique --> surv_declencheurs
  surv_historique --> sec_utilisateurs
  surv_replication --> surv_declencheurs
  surv_replication --> conf_parametrage
  sec_utilisateurs["Utilisateurs · Sécurité"]:::ext
  conf_parametrage["Paramétrage · Configuration"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Déclencheurs | Historique, Réplication | Historique, Réplication |
| Historique | Tableau de bord, Utilisateurs, Déclencheurs | Déclencheurs, Utilisateurs |
| Réplication | Tableau de bord, Paramétrage, Déclencheurs | Déclencheurs, Paramétrage |

## Cycles de vie (valider / invalider)

### Déclencheurs

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Actif
  Actif : Actif
  Inactif : Inactif
  Actif --> Inactif : Désactiver
  Inactif --> Actif : Activer

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Désactiver | Actif | **Inactif** | — |
| Activer | Inactif | **Actif** | — |
