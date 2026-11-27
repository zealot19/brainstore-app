# Configuration — flux

L'identité de l'entreprise, ses agences, ses devises et ses modèles de documents.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Configuration"])
  conf_parametrage["Paramétrage"]
  conf_devises["Devises"]
  conf_agences["Agences"]
  conf_modeles["Modèles de documents"]
  MENU --> conf_parametrage
  MENU --> conf_devises
  MENU --> conf_agences
  MENU --> conf_modeles
  conf_parametrage --> conf_devises
  conf_parametrage --> conf_modeles
  conf_parametrage --> surv_replication
  conf_devises --> conf_parametrage
  conf_agences --> sec_utilisateurs
  conf_agences --> conf_modeles
  conf_modeles --> conf_parametrage
  surv_replication["Réplication · Surveillance"]:::ext
  sec_utilisateurs["Utilisateurs · Sécurité"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Paramétrage | Devises, Modèles de documents, Réplication | Devises, Modèles de documents, Réplication |
| Devises | Paramétrage | Paramétrage |
| Agences | Utilisateurs | Utilisateurs, Modèles de documents |
| Modèles de documents | Paramétrage, Agences | Paramétrage |

## Cycles de vie (valider / invalider)

### Agences

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Active
  Active : Active
  Inactive : Inactive
  Active --> Inactive : Fermer l'agence
  Inactive --> Active : Rouvrir

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Fermer l'agence | Active | **Inactive** | Les utilisateurs rattachés ne pourront plus y travailler. |
| Rouvrir | Inactive | **Active** | — |
