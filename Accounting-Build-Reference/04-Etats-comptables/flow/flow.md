# États comptables — flux

Relevé, journal, grand livre, balance, bilan et compte de résultat SYSCOHADA.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["États comptables"])
  etat_releve["Relevé de compte"]
  etat_journal["Journal"]
  etat_grand_livre["Grand livre"]
  etat_balance["Balance"]
  etat_bilan["Bilan"]
  etat_resultat["Compte de résultat"]
  MENU --> etat_releve
  MENU --> etat_journal
  MENU --> etat_grand_livre
  MENU --> etat_balance
  MENU --> etat_bilan
  MENU --> etat_resultat
  etat_releve --> saisie_operations
  etat_journal --> saisie_operations
  etat_grand_livre --> saisie_operations
  etat_balance --> saisie_operations
  etat_bilan --> saisie_operations
  etat_resultat --> saisie_operations
  saisie_operations["Opérations · Saisies comptables"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Relevé de compte | Plan comptable | Opérations |
| Journal | Journaux comptables, Opérations | Opérations |
| Grand livre | Opérations | Opérations |
| Balance | Plan comptable | Opérations |
| Bilan | Tableau de bord, Exercices | Opérations |
| Compte de résultat | Tableau de bord | Opérations |

