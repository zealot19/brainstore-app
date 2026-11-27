# Gestion des RH — flux

Du recrutement au départ, tout le cycle de vie du salarié.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Gestion des RH"])
  rh_personnel["Personnel"]
  rh_dossier["Dossier salarié"]
  rh_personnel_employe["Personnel employé"]
  rh_personnel_exterieur["Personnel extérieur"]
  rh_stagiaires["Stagiaires"]
  rh_conges["Congés"]
  rh_absences["Absences"]
  rh_suspensions["Suspensions"]
  rh_jours_non_ouvrables["Jours non-ouvrables"]
  rh_promotions["Promotions"]
  rh_transferts["Transferts"]
  rh_missions["Missions"]
  rh_formations["Formations"]
  MENU --> rh_personnel
  MENU --> rh_personnel_employe
  MENU --> rh_personnel_exterieur
  MENU --> rh_stagiaires
  MENU --> rh_conges
  MENU --> rh_absences
  MENU --> rh_suspensions
  MENU --> rh_jours_non_ouvrables
  MENU --> rh_promotions
  MENU --> rh_transferts
  MENU --> rh_missions
  MENU --> rh_formations
  rh_personnel --> rh_dossier
  rh_personnel --> rh_personnel_employe
  rh_dossier --> rh_personnel
  rh_dossier --> rh_personnel_employe
  rh_dossier --> paie_salaires
  rh_personnel_employe --> rh_dossier
  rh_personnel_employe --> rh_promotions
  rh_personnel_employe --> rh_transferts
  rh_personnel_employe --> paie_elements
  rh_personnel_employe --> paie_salaires
  rh_personnel_exterieur --> conf_partenaires
  rh_personnel_exterieur --> paie_paiements
  rh_stagiaires --> rh_personnel
  rh_stagiaires --> paie_paiements
  rh_conges --> paie_paiements
  rh_conges --> paie_salaires
  rh_conges --> rap_fiche_presence
  rh_absences --> conf_permissions
  rh_absences --> paie_salaires
  rh_absences --> rap_fiche_presence
  rh_suspensions --> paie_salaires
  rh_jours_non_ouvrables --> rh_conges
  rh_jours_non_ouvrables --> rap_fiche_presence
  rh_promotions --> rh_personnel_employe
  rh_promotions --> conf_postes
  rh_promotions --> conf_grades
  rh_transferts --> rh_personnel_employe
  rh_transferts --> conf_departements
  rh_missions --> paie_paiements
  rh_missions --> rap_fiche_depenses
  rh_formations --> paie_paiements
  rh_formations --> rap_fiche_presence
  paie_salaires["Salaires · Gestion de la Paie"]:::ext
  paie_elements["Éléments de paie · Gestion de la Paie"]:::ext
  conf_partenaires["Partenaires · Configuration"]:::ext
  paie_paiements["Paiements · Gestion de la Paie"]:::ext
  rap_fiche_presence["Fiche de présence · Rapports"]:::ext
  conf_permissions["Permissions · Configuration"]:::ext
  conf_postes["Postes · Configuration"]:::ext
  conf_grades["Grades · Configuration"]:::ext
  conf_departements["Départements · Configuration"]:::ext
  rap_fiche_depenses["Fiche des dépenses · Rapports"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Personnel | Dossier salarié, Stagiaires, Liste du personnel | Dossier salarié, Personnel employé |
| Dossier salarié | Personnel, Personnel employé | Personnel, Personnel employé, Salaires |
| Personnel employé | Tableau de bord, Départements, Postes, Grades, Types de contrat, Personnel, Dossier salarié, Promotions, Transferts, Liste du personnel | Dossier salarié, Promotions, Transferts, Éléments de paie, Salaires |
| Personnel extérieur | Tableau de bord, Partenaires | Partenaires, Paiements |
| Stagiaires | Tableau de bord | Personnel, Paiements |
| Congés | Tableau de bord, Paramétrage, Jours non-ouvrables, Fiche de présence | Paiements, Salaires, Fiche de présence |
| Absences | Permissions, Fiche de présence | Permissions, Salaires, Fiche de présence |
| Suspensions | Menu | Salaires |
| Jours non-ouvrables | Fiche de présence | Congés, Fiche de présence |
| Promotions | Postes, Grades, Personnel employé | Personnel employé, Postes, Grades |
| Transferts | Personnel employé | Personnel employé, Départements |
| Missions | Fiche de présence | Paiements, Fiche des dépenses |
| Formations | Menu | Paiements, Fiche de présence |

## Cycles de vie (valider / invalider)

### Personnel

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Actif
  Actif : Actif
  Inactif : Inactif
  Actif --> Inactif : Désactiver
  Inactif --> Actif : Réactiver

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Désactiver | Actif | **Inactif** | Le salarié n'apparaîtra plus dans les listes de sélection. |
| Réactiver | Inactif | **Actif** | — |

### Personnel employé

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_cours
  En_cours : En cours
  Suspendu : Suspendu
  Arrêté : Arrêté
  En_cours --> Suspendu : Suspendre le contrat
  Suspendu --> En_cours : Lever la suspension
  En_cours --> Arrêté : Arrêter le contrat
  Suspendu --> Arrêté : Arrêter le contrat
  Arrêté --> En_cours : Invalider l'arrêt

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Suspendre le contrat | En cours | **Suspendu** | Le salarié sera exclu de la prochaine paie. |
| Lever la suspension | Suspendu | **En cours** | — |
| Arrêter le contrat | En cours, Suspendu | **Arrêté** | Fin définitive du contrat. Un solde de tout compte sera proposé. |
| Invalider l'arrêt | Arrêté | **En cours** | — |

### Personnel extérieur

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  En_cours : En cours
  Terminé : Terminé
  En_attente --> En_cours : Démarrer
  En_cours --> Terminé : Terminer
  En_cours --> En_attente : Invalider
  Terminé --> En_attente : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Démarrer | En attente | **En cours** | — |
| Terminer | En cours | **Terminé** | La prestation sera clôturée. |
| Invalider | En cours, Terminé | **En attente** | — |

### Stagiaires

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  En_cours : En cours
  Terminé : Terminé
  En_attente --> En_cours : Démarrer le stage
  En_cours --> Terminé : Terminer le stage
  En_cours --> En_attente : Invalider
  Terminé --> En_attente : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Démarrer le stage | En attente | **En cours** | — |
| Terminer le stage | En cours | **Terminé** | — |
| Invalider | En cours, Terminé | **En attente** | — |

### Congés

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  Validé : Validé
  Payé : Payé
  Rejeté : Rejeté
  En_attente --> Validé : Valider
  En_attente --> Rejeté : Rejeter
  Validé --> En_attente : Invalider
  Rejeté --> En_attente : Invalider
  Validé --> Payé : Marquer l'allocation payée

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | En attente | **Validé** | — |
| Rejeter | En attente | **Rejeté** | Saisie : Motif du rejet |
| Invalider | Validé, Rejeté | **En attente** | — |
| Marquer l'allocation payée | Validé | **Payé** | Un paiement « Allocation congé » sera créé (ou la rubrique CONGE ajoutée au bulletin). |

### Absences

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Saisie
  Saisie : Saisie
  Validée : Validée
  Saisie --> Validée : Valider
  Validée --> Saisie : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Saisie | **Validée** | — |
| Invalider | Validée | **Saisie** | — |

### Suspensions

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_cours
  En_cours : En cours
  Levée : Levée
  En_cours --> Levée : Lever la suspension
  Levée --> En_cours : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Lever la suspension | En cours | **Levée** | — |
| Invalider | Levée | **En cours** | — |

### Promotions

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  Appliquée : Appliquée
  Annulée : Annulée
  En_attente --> Appliquée : Valider et appliquer
  Appliquée --> En_attente : Invalider
  En_attente --> Annulée : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider et appliquer | En attente | **Appliquée** | Le contrat sera mis à jour (poste, grade, catégorie, salaire). |
| Invalider | Appliquée | **En attente** | — |
| Annuler | En attente | **Annulée** | — |

### Transferts

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  Appliqué : Appliqué
  Annulé : Annulé
  En_attente --> Appliqué : Valider et appliquer
  Appliqué --> En_attente : Invalider
  En_attente --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider et appliquer | En attente | **Appliqué** | L'agence et le département du contrat seront mis à jour. |
| Invalider | Appliqué | **En attente** | — |
| Annuler | En attente | **Annulé** | — |

### Missions

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validée : Validée
  Payée : Payée
  Annulée : Annulée
  Brouillon --> Validée : Valider
  Validée --> Brouillon : Invalider
  Validée --> Payée : Payer les frais
  Brouillon --> Annulée : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validée** | — |
| Invalider | Validée | **Brouillon** | — |
| Payer les frais | Validée | **Payée** | Un paiement « Frais de mission » sera généré. |
| Annuler | Brouillon | **Annulée** | — |

### Formations

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Planifiée
  Planifiée : Planifiée
  En_cours : En cours
  Terminée : Terminée
  Annulée : Annulée
  Planifiée --> En_cours : Démarrer
  En_cours --> Terminée : Valider la fin
  En_cours --> Planifiée : Invalider
  Terminée --> Planifiée : Invalider
  Planifiée --> Annulée : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Démarrer | Planifiée | **En cours** | — |
| Valider la fin | En cours | **Terminée** | — |
| Invalider | En cours, Terminée | **Planifiée** | — |
| Annuler | Planifiée | **Annulée** | — |
