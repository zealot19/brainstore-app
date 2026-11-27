# Tableau de bord — flux

L'état de santé de la plateforme en un coup d'œil.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Tableau de bord"])
  tableau_de_bord["Tableau de bord"]
  MENU --> tableau_de_bord
  tableau_de_bord --> sec_utilisateurs
  tableau_de_bord --> sec_modules
  tableau_de_bord --> sec_sauvegardes
  tableau_de_bord --> surv_historique
  tableau_de_bord --> surv_replication
  sec_utilisateurs["Utilisateurs · Sécurité"]:::ext
  sec_modules["Modules · Sécurité"]:::ext
  sec_sauvegardes["Sauvegardes · Sécurité"]:::ext
  surv_historique["Historique · Surveillance"]:::ext
  surv_replication["Réplication · Surveillance"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Tableau de bord | Menu | Utilisateurs, Modules, Sauvegardes, Historique, Réplication |

