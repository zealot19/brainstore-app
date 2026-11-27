# Gestion de la Paie — flux

Préparer, simuler, valider, clôturer et payer.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Gestion de la Paie"])
  paie_elements["Éléments de paie"]
  paie_prets["Prêts / Avances"]
  paie_salaires["Salaires"]
  paie_paiements["Paiements"]
  MENU --> paie_elements
  MENU --> paie_prets
  MENU --> paie_salaires
  MENU --> paie_paiements
  paie_elements --> conf_avantages
  paie_elements --> paie_salaires
  paie_prets --> paie_salaires
  paie_prets --> paie_paiements
  paie_salaires --> paie_elements
  paie_salaires --> paie_prets
  paie_salaires --> paie_paiements
  paie_salaires --> rap_fiche_paie
  paie_salaires --> rap_tele_declaration
  paie_paiements --> paie_salaires
  paie_paiements --> conf_tresorerie
  paie_paiements --> rap_fiche_depenses
  conf_avantages["Avantages de salaire · Configuration"]:::ext
  rap_fiche_paie["Fiche de paie · Rapports"]:::ext
  rap_tele_declaration["Télé-déclaration · Rapports"]:::ext
  conf_tresorerie["Trésorerie · Configuration"]:::ext
  rap_fiche_depenses["Fiche des dépenses · Rapports"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Éléments de paie | Avantages de salaire, Personnel employé, Salaires | Avantages de salaire, Salaires |
| Prêts / Avances | Salaires | Salaires, Paiements |
| Salaires | Tableau de bord, Paramétrage, Retenues sur salaire, Dossier salarié, Personnel employé, Congés, Absences, Suspensions, Éléments de paie, Prêts / Avances, Paiements, Fiche de paie, Télé-déclaration | Éléments de paie, Prêts / Avances, Paiements, Fiche de paie, Télé-déclaration |
| Paiements | Tableau de bord, Trésorerie, Partenaires, Types de dépense, Personnel extérieur, Stagiaires, Congés, Missions, Formations, Prêts / Avances, Salaires, Fiche des dépenses | Salaires, Trésorerie, Fiche des dépenses |

## Cycles de vie (valider / invalider)

### Prêts / Avances

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_attente
  En_attente : En attente
  Validé : Validé
  Remboursé : Remboursé
  Rejeté : Rejeté
  En_attente --> Validé : Valider
  En_attente --> Rejeté : Rejeter
  Validé --> En_attente : Invalider
  Rejeté --> En_attente : Invalider
  Validé --> Remboursé : Solder

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | En attente | **Validé** | Le prêt sera décaissé et les mensualités retenues à partir du mois de début. |
| Rejeter | En attente | **Rejeté** | — |
| Invalider | Validé, Rejeté | **En attente** | — |
| Solder | Validé | **Remboursé** | Le reste dû sera considéré comme remboursé. |

### Paiements

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Brouillon
  Brouillon : Brouillon
  Validé : Validé
  Annulé : Annulé
  Brouillon --> Validé : Valider
  Validé --> Brouillon : Invalider
  Brouillon --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Brouillon | **Validé** | Le paiement sera comptabilisé en trésorerie. |
| Invalider | Validé | **Brouillon** | — |
| Annuler | Brouillon | **Annulé** | — |

### Salaires

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Simule : Lancer la simulation
  Simule --> Valide : Valider
  Valide --> Simule : Invalider
  Valide --> Cloture : Clôturer la période
  Cloture --> Valide : Annuler la clôture
  Simule --> [*] : Supprimer
```


