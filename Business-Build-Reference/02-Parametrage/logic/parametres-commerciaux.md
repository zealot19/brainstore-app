# Paramétrage

> Paramétrage · écran `parametres-commerciaux` · ancre de l'application : `index.html#parametrage`

## Objectif

Paramétrage de l'existant : localisation par défaut, « Config génération » (mode, format, taille, dernier numéro pour 23 objets) et paramètres d'archivage ; plus la fiscalité et les règles de crédit et de stock.

## Composition de l'écran



## Paramètres

### Fiscalité

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| TVA (%) | `tva` | number | 19.25 |
| Précompte, tiers inscrit (%) | `precompteInscrit` | number | 1 |
| Précompte, tiers non inscrit (%) | `precompteNonInscrit` | number | 5 |
| Droit d'accise (%) | `droitAccise` | number | 25 |
| Délai de paiement par défaut (jours) | `delaiPaiement` | number | 30 |

### Crédit et stock

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Seuil d'endettement client par défaut (XAF) | `seuilEndettement` | number | 5000000 |
| Autoriser une vente au-delà du seuil | `autoriserDepassement` | toggle | Non |
| Autoriser le stock négatif | `stockNegatif` | toggle | Non |
| Alertes de stock | `alerteStock` | toggle | Oui |
| Localisation par défaut | `localDefaut` | text | A1 |

### Numérotation · référentiels

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Client · génération | `gen_client` | select | Automatique |
| Client · format | `fmt_client` | text | CLT-%n |
| Client · dernier numéro | `last_client` | number | 0 |
| Fournisseur · génération | `gen_fsseur` | select | Automatique |
| Fournisseur · format | `fmt_fsseur` | text | SUP-%n |
| Fournisseur · dernier numéro | `last_fsseur` | number | 0 |
| Commercial · génération | `gen_commercial` | select | Automatique |
| Commercial · format | `fmt_commercial` | text | COM-%n |
| Commercial · dernier numéro | `last_commercial` | number | 0 |
| Banque · génération | `gen_banque` | select | Manuel |
| Banque · format | `fmt_banque` | text | BANK-%n |
| Banque · dernier numéro | `last_banque` | number | 0 |
| Caisse · génération | `gen_caisse` | select | Semi-automatique |
| Caisse · format | `fmt_caisse` | text | CASH-%n |
| Caisse · dernier numéro | `last_caisse` | number | 0 |
| Article · génération | `gen_article` | select | Automatique |
| Article · format | `fmt_article` | text | ART-%n |
| Article · dernier numéro | `last_article` | number | 0 |
| Emballage · génération | `gen_emballage` | select | Automatique |
| Emballage · format | `fmt_emballage` | text | EMB-%n |
| Emballage · dernier numéro | `last_emballage` | number | 0 |
| Magasin · génération | `gen_magasin` | select | Automatique |
| Magasin · format | `fmt_magasin` | text | MAG-%n |
| Magasin · dernier numéro | `last_magasin` | number | 0 |

### Numérotation · documents

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Demande de prix · génération | `gen_demande` | select | Automatique |
| Demande de prix · format | `fmt_demande` | text | DP%n/%Y |
| Demande de prix · dernier numéro | `last_demande` | number | 0 |
| Devis · génération | `gen_devis` | select | Automatique |
| Devis · format | `fmt_devis` | text | DV%n/%Y |
| Devis · dernier numéro | `last_devis` | number | 0 |
| Commande · génération | `gen_commande` | select | Automatique |
| Commande · format | `fmt_commande` | text | BC%n/%Y |
| Commande · dernier numéro | `last_commande` | number | 0 |
| Livraison · génération | `gen_livraison` | select | Automatique |
| Livraison · format | `fmt_livraison` | text | BL%n/%Y |
| Livraison · dernier numéro | `last_livraison` | number | 0 |
| Retour · génération | `gen_retour` | select | Automatique |
| Retour · format | `fmt_retour` | text | RET-%n |
| Retour · dernier numéro | `last_retour` | number | 0 |
| Facture DOIT · génération | `gen_facture` | select | Automatique |
| Facture DOIT · format | `fmt_facture` | text | INV-%n |
| Facture DOIT · dernier numéro | `last_facture` | number | 0 |
| Facture AVOIR · génération | `gen_avoir` | select | Automatique |
| Facture AVOIR · format | `fmt_avoir` | text | NOTE-%n |
| Facture AVOIR · dernier numéro | `last_avoir` | number | 0 |
| Contrat d'abonnement · génération | `gen_contrat` | select | Automatique |
| Contrat d'abonnement · format | `fmt_contrat` | text | CT%n/%Y |
| Contrat d'abonnement · dernier numéro | `last_contrat` | number | 0 |

### Numérotation · trésorerie

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Dépense · génération | `gen_depense` | select | Automatique |
| Dépense · format | `fmt_depense` | text | EXP-%n |
| Dépense · dernier numéro | `last_depense` | number | 2090 |
| Recette · génération | `gen_recette` | select | Automatique |
| Recette · format | `fmt_recette` | text | INC-%n |
| Recette · dernier numéro | `last_recette` | number | 43 |
| Transfert · génération | `gen_transfert` | select | Automatique |
| Transfert · format | `fmt_transfert` | text | TRF-%n |
| Transfert · dernier numéro | `last_transfert` | number | 541 |
| Opération client · génération | `gen_regclt` | select | Automatique |
| Opération client · format | `fmt_regclt` | text | REG-%n |
| Opération client · dernier numéro | `last_regclt` | number | 0 |
| Opération fournisseur · génération | `gen_regfss` | select | Automatique |
| Opération fournisseur · format | `fmt_regfss` | text | RGF-%n |
| Opération fournisseur · dernier numéro | `last_regfss` | number | 0 |
| Reçu de règlement · génération | `gen_recu` | select | Automatique |
| Reçu de règlement · format | `fmt_recu` | text | %n/%Y |
| Reçu de règlement · dernier numéro | `last_recu` | number | 0 |
| Ordre de virement · génération | `gen_virement` | select | Automatique |
| Ordre de virement · format | `fmt_virement` | text | OV%n/%Y |
| Ordre de virement · dernier numéro | `last_virement` | number | 0 |

### Archivage

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Demandes | `archDemande` | date | 2025-12-31 |
| Devis | `archDevis` | date | 2025-12-31 |
| Commandes | `archCommande` | date | 2025-12-31 |
| Livraisons | `archLivraison` | date | 2025-12-31 |
| Retours | `archRetour` | date | 2025-12-31 |
| Factures DOIT | `archFacture` | date | 2024-12-31 |
| Factures AVOIR | `archAvoir` | date | 2024-12-31 |
| Règlements | `archReglement` | date | 2024-12-31 |
| Opérations diverses | `archRegul` | date | 2024-12-31 |
| Historique de stock | `archStock` | date | 2024-12-31 |

## Règles de gestion

- Format : contient %n.
- Dernier numéro ≥ plus grand numéro existant.
- Taux de TVA et de précompte : à confirmer avec le conseil fiscal (paramètres).

## Implémentation

- Model `BusinessSettings` 1-1 société + `NumberingRule(key, mode, format, size, last)`.

### Front-end

- Route Django `/param/parametrage/` (templates) ou Next.js `app/param/parametrage/page.tsx`.
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Devis, Factures, Inventaire
