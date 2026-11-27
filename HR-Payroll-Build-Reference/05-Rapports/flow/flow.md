# Rapports — flux

Les états officiels, prêts à imprimer et à déclarer.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Rapports"])
  rap_fiche_presence["Fiche de présence"]
  rap_fiche_paie["Fiche de paie"]
  rap_fiche_depenses["Fiche des dépenses"]
  rap_liste_personnel["Liste du personnel"]
  rap_tele_declaration["Télé-déclaration"]
  MENU --> rap_fiche_presence
  MENU --> rap_fiche_paie
  MENU --> rap_fiche_depenses
  MENU --> rap_liste_personnel
  MENU --> rap_tele_declaration
  rap_fiche_presence --> rh_absences
  rap_fiche_presence --> rh_conges
  rap_fiche_presence --> rh_missions
  rap_fiche_presence --> rh_jours_non_ouvrables
  rap_fiche_paie --> paie_salaires
  rap_fiche_depenses --> paie_paiements
  rap_liste_personnel --> rh_personnel
  rap_liste_personnel --> rh_personnel_employe
  rap_tele_declaration --> paie_salaires
  rh_absences["Absences · Gestion des RH"]:::ext
  rh_conges["Congés · Gestion des RH"]:::ext
  rh_missions["Missions · Gestion des RH"]:::ext
  rh_jours_non_ouvrables["Jours non-ouvrables · Gestion des RH"]:::ext
  paie_salaires["Salaires · Gestion de la Paie"]:::ext
  paie_paiements["Paiements · Gestion de la Paie"]:::ext
  rh_personnel["Personnel · Gestion des RH"]:::ext
  rh_personnel_employe["Personnel employé · Gestion des RH"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Fiche de présence | Emploi du temps, Congés, Absences, Jours non-ouvrables, Formations | Absences, Congés, Missions, Jours non-ouvrables |
| Fiche de paie | Salaires | Salaires |
| Fiche des dépenses | Types de dépense, Missions, Paiements | Paiements |
| Liste du personnel | Menu | Personnel, Personnel employé |
| Télé-déclaration | Salaires | Salaires |

