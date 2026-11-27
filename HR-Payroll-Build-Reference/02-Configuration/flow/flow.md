# Configuration — flux

Les règles du jeu : structure, référentiels et moteur de calcul.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Configuration"])
  conf_parametrage["Paramétrage"]
  conf_departements["Départements"]
  conf_postes["Postes"]
  conf_tresorerie["Trésorerie"]
  conf_grades["Grades"]
  conf_partenaires["Partenaires"]
  conf_types_contrat["Types de contrat"]
  conf_types_depense["Types de dépense"]
  conf_assiettes["Assiettes de salaire"]
  conf_avantages["Avantages de salaire"]
  conf_retenues["Retenues sur salaire"]
  conf_permissions["Permissions"]
  conf_emploi_du_temps["Emploi du temps"]
  conf_baremes["Barèmes"]
  conf_reglementations["Réglementations"]
  MENU --> conf_parametrage
  MENU --> conf_departements
  MENU --> conf_postes
  MENU --> conf_tresorerie
  MENU --> conf_grades
  MENU --> conf_partenaires
  MENU --> conf_types_contrat
  MENU --> conf_types_depense
  MENU --> conf_assiettes
  MENU --> conf_avantages
  MENU --> conf_retenues
  MENU --> conf_permissions
  MENU --> conf_emploi_du_temps
  MENU --> conf_baremes
  MENU --> conf_reglementations
  conf_parametrage --> tableau_de_bord
  conf_parametrage --> paie_salaires
  conf_parametrage --> rh_conges
  conf_departements --> conf_postes
  conf_departements --> rh_personnel_employe
  conf_postes --> rh_personnel_employe
  conf_postes --> rh_promotions
  conf_tresorerie --> paie_paiements
  conf_tresorerie --> conf_partenaires
  conf_grades --> rh_personnel_employe
  conf_grades --> rh_promotions
  conf_partenaires --> conf_retenues
  conf_partenaires --> rh_personnel_exterieur
  conf_partenaires --> paie_paiements
  conf_types_contrat --> rh_personnel_employe
  conf_types_depense --> paie_paiements
  conf_types_depense --> rap_fiche_depenses
  conf_assiettes --> conf_avantages
  conf_assiettes --> conf_retenues
  conf_avantages --> paie_elements
  conf_avantages --> conf_assiettes
  conf_avantages --> conf_reglementations
  conf_retenues --> conf_baremes
  conf_retenues --> conf_assiettes
  conf_retenues --> paie_salaires
  conf_permissions --> rh_absences
  conf_emploi_du_temps --> conf_postes
  conf_emploi_du_temps --> rap_fiche_presence
  conf_baremes --> conf_retenues
  conf_baremes --> conf_reglementations
  conf_reglementations --> conf_avantages
  conf_reglementations --> conf_retenues
  conf_reglementations --> conf_baremes
  tableau_de_bord["Tableau de bord · Tableau de bord"]:::ext
  paie_salaires["Salaires · Gestion de la Paie"]:::ext
  rh_conges["Congés · Gestion des RH"]:::ext
  rh_personnel_employe["Personnel employé · Gestion des RH"]:::ext
  rh_promotions["Promotions · Gestion des RH"]:::ext
  paie_paiements["Paiements · Gestion de la Paie"]:::ext
  rh_personnel_exterieur["Personnel extérieur · Gestion des RH"]:::ext
  rap_fiche_depenses["Fiche des dépenses · Rapports"]:::ext
  paie_elements["Éléments de paie · Gestion de la Paie"]:::ext
  rh_absences["Absences · Gestion des RH"]:::ext
  rap_fiche_presence["Fiche de présence · Rapports"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Paramétrage | Menu | Tableau de bord, Salaires, Congés |
| Départements | Transferts | Postes, Personnel employé |
| Postes | Départements, Emploi du temps, Promotions | Personnel employé, Promotions |
| Trésorerie | Paiements | Paiements, Partenaires |
| Grades | Promotions | Personnel employé, Promotions |
| Partenaires | Trésorerie, Personnel extérieur | Retenues sur salaire, Personnel extérieur, Paiements |
| Types de contrat | Menu | Personnel employé |
| Types de dépense | Menu | Paiements, Fiche des dépenses |
| Assiettes de salaire | Avantages de salaire, Retenues sur salaire | Avantages de salaire, Retenues sur salaire |
| Avantages de salaire | Assiettes de salaire, Réglementations, Éléments de paie | Éléments de paie, Assiettes de salaire, Réglementations |
| Retenues sur salaire | Partenaires, Assiettes de salaire, Barèmes, Réglementations | Barèmes, Assiettes de salaire, Salaires |
| Permissions | Absences | Absences |
| Emploi du temps | Menu | Postes, Fiche de présence |
| Barèmes | Retenues sur salaire, Réglementations | Retenues sur salaire, Réglementations |
| Réglementations | Avantages de salaire, Barèmes | Avantages de salaire, Retenues sur salaire, Barèmes |

