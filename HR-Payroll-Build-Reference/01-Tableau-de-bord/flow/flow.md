# Tableau de bord — flux

Le pouls de l'entreprise en un coup d'œil.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Tableau de bord"])
  tableau_de_bord["Tableau de bord"]
  MENU --> tableau_de_bord
  tableau_de_bord --> rh_personnel_employe
  tableau_de_bord --> rh_personnel_exterieur
  tableau_de_bord --> rh_stagiaires
  tableau_de_bord --> paie_salaires
  tableau_de_bord --> paie_paiements
  tableau_de_bord --> rh_conges
  rh_personnel_employe["Personnel employé · Gestion des RH"]:::ext
  rh_personnel_exterieur["Personnel extérieur · Gestion des RH"]:::ext
  rh_stagiaires["Stagiaires · Gestion des RH"]:::ext
  paie_salaires["Salaires · Gestion de la Paie"]:::ext
  paie_paiements["Paiements · Gestion de la Paie"]:::ext
  rh_conges["Congés · Gestion des RH"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Tableau de bord | Paramétrage | Personnel employé, Personnel extérieur, Stagiaires, Salaires, Paiements, Congés |

