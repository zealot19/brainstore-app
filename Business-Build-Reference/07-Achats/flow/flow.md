# Achats — flux

De la demande de prix à la facture fournisseur.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Achats"])
  achat_demande["Demandes de prix"]
  achat_devis["Devis"]
  achat_commande["Commandes"]
  achat_livraison["Livraisons"]
  achat_retour["Retours"]
  achat_facture["Factures"]
  achat_avoir["Avoirs"]
  MENU --> achat_demande
  MENU --> achat_devis
  MENU --> achat_commande
  MENU --> achat_livraison
  MENU --> achat_retour
  MENU --> achat_facture
  MENU --> achat_avoir
  achat_demande --> achat_devis
  achat_devis --> achat_commande
  achat_devis --> achat_facture
  achat_commande --> achat_livraison
  achat_commande --> achat_facture
  achat_livraison --> achat_facture
  achat_livraison --> achat_retour
  achat_livraison --> stock_mouvements
  achat_retour --> achat_avoir
  achat_retour --> stock_mouvements
  achat_facture --> achat_avoir
  achat_facture --> regl_achat
  stock_mouvements["Livraisons et retours · Gestion du stock"]:::ext
  regl_achat["Règlements fournisseurs · Règlements"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Demandes de prix | Fournisseurs | Devis |
| Devis | Paramétrage, Demandes de prix | Commandes, Factures |
| Commandes | Devis | Livraisons, Factures |
| Livraisons | Commandes | Factures, Retours, Livraisons et retours |
| Retours | Livraisons | Avoirs, Livraisons et retours |
| Factures | Tableau de bord, Fournisseurs, Devis, Commandes, Livraisons, Règlements fournisseurs | Avoirs, Règlements fournisseurs |
| Avoirs | Retours, Factures | — |

## Cycles de vie (valider / invalider)

### Demandes de prix

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_traitée
  Non_traitée : Non traitée
  Traitée : Traitée
  Annulée : Annulée
  Non_traitée --> Traitée : Marquer traitée
  Non_traitée --> Annulée : Annuler
  Traitée --> Non_traitée : Invalider
  Annulée --> Non_traitée : Invalider

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Marquer traitée | Non traitée | **Traitée** | — |
| Annuler | Non traitée | **Annulée** | Saisie : Motif |
| Invalider | Traitée, Annulée | **Non traitée** | — |

### Devis

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_validé
  Non_validé : Non validé
  Validé : Validé
  Annulé : Annulé
  Non_validé --> Validé : Valider
  Validé --> Non_validé : Invalider
  Non_validé --> Annulé : Annuler
  Validé --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider | Non validé | **Validé** | — |
| Invalider | Validé | **Non validé** | — |
| Annuler | Non validé, Validé | **Annulé** | Saisie : Motif |

### Commandes

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_livrée
  Non_livrée : Non livrée
  Partiellement_livrée : Partiellement livrée
  Livrée : Livrée
  Annulée : Annulée
  Non_livrée --> Annulée : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Annuler | Non livrée | **Annulée** | Saisie : Motif |

### Livraisons

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_livrée
  Non_livrée : Non livrée
  Livrée : Livrée
  Annulée : Annulée
  Non_livrée --> Livrée : Valider la livraison
  Livrée --> Non_livrée : Invalider
  Non_livrée --> Annulée : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider la livraison | Non livrée | **Livrée** | Le stock est mis à jour (entrée pour un achat, sortie pour une vente). |
| Invalider | Livrée | **Non livrée** | Saisie : Motif |
| Annuler | Non livrée | **Annulée** | Saisie : Motif |

### Retours

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_retourné
  Non_retourné : Non retourné
  Retourné : Retourné
  Annulé : Annulé
  Non_retourné --> Retourné : Valider le retour
  Non_retourné --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Valider le retour | Non retourné | **Retourné** | Le stock est corrigé (sortie pour un retour fournisseur, entrée pour un retour client). |
| Annuler | Non retourné | **Annulé** | Saisie : Motif |

### Factures

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_réglée
  Non_réglée : Non réglée
  Partiellement_réglée : Partiellement réglée
  Réglée : Réglée
  Annulée : Annulée
  Non_réglée --> Annulée : Annuler la facture

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Annuler la facture | Non réglée | **Annulée** | Saisie : Motif (un avoir est préférable pour une facture transmise) |

### Avoirs

```mermaid
stateDiagram-v2
  direction LR
  [*] --> Non_réglé
  Non_réglé : Non réglé
  Réglé : Réglé
  Annulé : Annulé
  Non_réglé --> Annulé : Annuler

```

| Action | Depuis | Vers | Confirmation |
|---|---|---|---|
| Annuler | Non réglé | **Annulé** | Saisie : Motif |
