# Ventes — flux

Du devis à la facture client et à l'avoir.

## Navigation

Traits pleins : liens de navigation déclenchés par une action de l'écran (bouton, ligne, menu •••). Cadres pointillés : écrans d'un autre menu.

```mermaid
flowchart LR
  MENU(["Ventes"])
  vente_demande["Demandes de prix"]
  vente_devis["Devis"]
  vente_commande["Commandes"]
  vente_livraison["Livraisons"]
  vente_retour["Retours"]
  vente_facture["Factures"]
  vente_avoir["Avoirs"]
  MENU --> vente_demande
  MENU --> vente_devis
  MENU --> vente_commande
  MENU --> vente_livraison
  MENU --> vente_retour
  MENU --> vente_facture
  MENU --> vente_avoir
  vente_demande --> vente_devis
  vente_devis --> vente_commande
  vente_devis --> vente_facture
  vente_commande --> vente_livraison
  vente_commande --> vente_facture
  vente_livraison --> vente_facture
  vente_livraison --> vente_retour
  vente_livraison --> stock_mouvements
  vente_retour --> vente_avoir
  vente_retour --> stock_mouvements
  vente_facture --> vente_avoir
  vente_facture --> regl_vente
  stock_mouvements["Livraisons et retours · Gestion du stock"]:::ext
  regl_vente["Règlements clients · Règlements"]:::ext
  classDef ext fill:#fff,stroke:#999,stroke-dasharray:4 3,color:#555
  classDef default fill:#fff,stroke:#111,color:#111
  style MENU fill:#111,color:#fff,stroke:#111
```

## Liens écran par écran

| Écran | Arrive depuis | Mène vers |
|---|---|---|
| Demandes de prix | Menu | Devis |
| Devis | Clients, Demandes de prix | Commandes, Factures |
| Commandes | Devis | Livraisons, Factures |
| Livraisons | Commandes | Factures, Retours, Livraisons et retours |
| Retours | Livraisons | Avoirs, Livraisons et retours |
| Factures | Tableau de bord, Paramétrage, Clients, Articles, Emballages, Devis, Commandes, Livraisons, Point de vente, Règlements clients | Avoirs, Règlements clients |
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
