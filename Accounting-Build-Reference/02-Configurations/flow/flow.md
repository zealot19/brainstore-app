# Configurations — flux

Paramètres, exercices, plan comptable, modèles de saisie et journaux.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Configurations"])
  conf_parametrage["Paramétrage"]
  conf_exercices["Exercices"]
  conf_plan["Plan comptable"]
  conf_modeles["Modèles de saisie"]
  conf_journaux["Journaux comptables"]
  MENU --> conf_parametrage
  MENU --> conf_exercices
  MENU --> conf_plan
  MENU --> conf_modeles
  MENU --> conf_journaux
  conf_parametrage --> conf_exercices
  conf_parametrage --> saisie_operations
  conf_exercices --> conf_parametrage
  conf_exercices --> etat_bilan
  conf_plan --> etat_releve
  conf_plan --> etat_balance
  conf_plan --> saisie_operations
  conf_modeles --> saisie_operations
  conf_journaux --> saisie_operations
  conf_journaux --> etat_journal
  saisie_operations["Opérations · Saisies comptables"]:::ext
  etat_bilan["Bilan · États comptables"]:::ext
  etat_releve["Relevé de compte · États comptables"]:::ext
  etat_balance["Balance · États comptables"]:::ext
  etat_journal["Journal · États comptables"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Paramétrage | Exercices | Exercices, Opérations |
| Exercices | Paramétrage | Paramétrage, Bilan |
| Plan comptable | Menu | Relevé de compte, Balance, Opérations |
| Modèles de saisie | Opérations | Opérations |
| Journaux comptables | Opérations | Opérations, Journal |

## Cycles de vie (valider / invalider)

### Exercices

```mermaid
stateDiagram-v2
  direction LR
  [*] --> En_cours
  En_cours : En cours
  Clôturé : Clôturé
  Annulé : Annulé
  En_cours --> Clôturé : Clôturer l'exercice
  Clôturé --> En_cours : Rouvrir
  En_cours --> Annulé : Annuler l'exercice

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Clôturer l'exercice | En cours | **Clôturé** | — |
| Rouvrir | Clôturé | **En cours** | Saisie : Motif de la réouverture |
| Annuler l'exercice | En cours | **Annulé** | Saisie : Motif |

### Plan comptable

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Ouvert
  Ouvert : Ouvert
  Fermé : Fermé
  Ouvert --> Fermé : Fermer le compte
  Fermé --> Ouvert : Ouvrir le compte

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Fermer le compte | Ouvert | **Fermé** | Plus aucune écriture ne pourra être imputée sur ce compte ni sur ses sous-comptes. |
| Ouvrir le compte | Fermé | **Ouvert** | — |

### Modèles de saisie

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

### Journaux comptables

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Ouvert
  Ouvert : Ouvert
  Fermé : Fermé
  Ouvert --> Fermé : Fermer
  Fermé --> Ouvert : Ouvrir

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Fermer | Ouvert | **Fermé** | Plus aucune écriture ne pourra être saisie dans ce journal. |
| Ouvrir | Fermé | **Ouvert** | — |
