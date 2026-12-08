# Tableau de bord — flux

La santé financière de l'exercice en un coup d'œil.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Tableau de bord"])
  tableau_de_bord["Tableau de bord"]
  MENU --> tableau_de_bord
  tableau_de_bord --> saisie_operations
  tableau_de_bord --> saisie_transactions
  tableau_de_bord --> etat_bilan
  tableau_de_bord --> etat_resultat
  saisie_operations["Opérations · Saisies comptables"]:::ext
  saisie_transactions["Transactions · Saisies comptables"]:::ext
  etat_bilan["Bilan · États comptables"]:::ext
  etat_resultat["Compte de résultat · États comptables"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Tableau de bord | Menu | Opérations, Transactions, Bilan, Compte de résultat |

