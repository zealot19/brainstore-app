# Sécurité — flux

Qui peut entrer, et ce que chacun peut faire, module par module.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Sécurité"])
  sec_profils["Profils"]
  sec_utilisateurs["Utilisateurs"]
  sec_modules["Modules"]
  sec_sauvegardes["Sauvegardes"]
  sec_import_export["Import / Export"]
  MENU --> sec_profils
  MENU --> sec_utilisateurs
  MENU --> sec_modules
  MENU --> sec_sauvegardes
  MENU --> sec_import_export
  sec_profils --> sec_utilisateurs
  sec_profils --> sec_modules
  sec_utilisateurs --> sec_profils
  sec_utilisateurs --> conf_agences
  sec_utilisateurs --> surv_historique
  sec_utilisateurs --> mail_comptes
  sec_modules --> sec_sauvegardes
  sec_modules --> sec_profils
  sec_sauvegardes --> sec_modules
  sec_import_export --> sec_sauvegardes
  conf_agences["Agences · Configuration"]:::ext
  surv_historique["Historique · Surveillance"]:::ext
  mail_comptes["Comptes e-mail · Client de messagerie"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Profils | Utilisateurs, Modules | Utilisateurs, Modules |
| Utilisateurs | Tableau de bord, Agences, Profils, Comptes e-mail, Historique | Profils, Agences, Historique, Comptes e-mail |
| Modules | Tableau de bord, Profils, Sauvegardes | Sauvegardes, Profils |
| Sauvegardes | Tableau de bord, Modules, Import / Export | Modules |
| Import / Export | Menu | Sauvegardes |

## Cycles de vie (valider / invalider)

### Profils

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
| Désactiver | Actif | **Inactif** | Les utilisateurs perdent immédiatement les droits de ce profil. |
| Réactiver | Inactif | **Actif** | — |

### Utilisateurs

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Actif
  Actif : Actif
  Verrouillé : Verrouillé
  Inactif : Inactif
  Actif --> Verrouillé : Verrouiller le compte
  Verrouillé --> Actif : Déverrouiller
  Actif --> Inactif : Désactiver
  Verrouillé --> Inactif : Désactiver
  Inactif --> Actif : Réactiver

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Verrouiller le compte | Actif | **Verrouillé** | Saisie : Motif du verrouillage |
| Déverrouiller | Verrouillé | **Actif** | — |
| Désactiver | Actif, Verrouillé | **Inactif** | L'utilisateur ne pourra plus se connecter. Ses sessions ouvertes sont fermées. |
| Réactiver | Inactif | **Actif** | — |
