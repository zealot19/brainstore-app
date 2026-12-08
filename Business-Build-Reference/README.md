# Brainstore G-Business — Build reference

Proposition de refonte du module **G-Business V 2.0.5** (gestion commerciale : partenaires, trésorerie, catalogue, stock, achats, ventes, abonnements, point de vente, règlements), documentée écran par écran.

**Ouvrir `index.html`** : l'application complète, fonctionnelle sans backend (données de démonstration en mémoire : activité 2026 d'une compagnie de transport qui vend des pièces, lubrifiants, pneus, locations et abonnements de transport du personnel), avec visite guidée, recherche ⌘K et bouton **Spec** sur chaque écran.

Spécification backend et base de données : **`BUSINESS-BACKEND-DATABASE-SPEC.md`**.

## Structure

```
Business-Build-Reference/
├── index.html                ← prototype complet (autonome)
├── assets/                   ← app.css · data.js (spec + données) · engine.js
├── 01-Tableau-de-bord/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 02-Parametrage/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 03-Partenaires/
│   ├── screens/   6 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     3 documents
├── 04-Tresorerie/
│   ├── screens/   4 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     2 documents
├── 05-Articles/
│   ├── screens/   10 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     5 documents
├── 06-Gestion-du-stock/
│   ├── screens/   8 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     4 documents
├── 07-Achats/
│   ├── screens/   14 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     7 documents
├── 08-Ventes/
│   ├── screens/   14 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     7 documents
├── 09-Abonnements/
│   ├── screens/   6 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     3 documents
├── 10-Point-de-vente/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 11-Operations-diverses/
│   ├── screens/   12 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     6 documents
├── 12-Reglements/
│   ├── screens/   4 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     2 documents
├── 13-Statistiques/
│   ├── screens/   8 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     8 documents
```

## Menus

### Tableau de bord

Chiffre d'affaires, soldes, échéanciers, taxes et stock.

- **Tableau de bord** — Ventes, soldes, échéanciers, taxes et stock.

### Paramétrage

Numérotation, fiscalité, stock et archivage.

- **Paramétrage** — Numérotation, fiscalité, stock et archivage.

### Partenaires

Clients, fournisseurs et commerciaux.

- **Clients** — Les clients, leur encours et leurs conditions de paiement.
- **Fournisseurs** — Les fournisseurs, nos dettes et leurs conditions.
- **Commerciaux** — Les commerciaux et leur portefeuille.

### Trésorerie

Banques, Mobile Money et caisses.

- **Banques** — Comptes bancaires et comptes marchands Mobile Money.
- **Caisses** — Les caisses, leur solde et leur billetage.

### Articles

Catalogue : familles, unités, promotions, articles et emballages.

- **Familles** — Le classement des articles.
- **Unités** — Les unités de vente et de stock.
- **Promotions et soldes** — Des remises datées, rattachées aux articles.
- **Articles** — Marchandises, matières, produits et services, avec prix et stock.
- **Emballages** — Emballages récupérables (consignés) ou perdus.

### Gestion du stock

Magasins, inventaire, mouvements et historique.

- **Magasins** — Les lieux de stockage et leurs responsables.
- **Inventaire** — Le stock par magasin, emplacement et lot ; entrées, sorties et transformations.
- **Livraisons et retours** — Les entrées et sorties de stock générées par les livraisons, retours et ventes.
- **Historique** — Tous les mouvements avec stock initial, final et marge.

### Achats

De la demande de prix à la facture fournisseur.

- **Demandes de prix** — Demander des prix aux fournisseurs.
- **Devis** — Les offres des fournisseurs, à comparer et valider.
- **Commandes** — Les bons de commande passés aux fournisseurs.
- **Livraisons** — Les réceptions de marchandises, qui entrent en stock.
- **Retours** — Les marchandises renvoyées aux fournisseurs.
- **Factures** — Les factures des fournisseurs : nos dettes.
- **Avoirs** — Les avoirs reçus des fournisseurs.

### Ventes

Du devis à la facture client et à l'avoir.

- **Demandes de prix** — Les demandes de prix reçues des clients.
- **Devis** — Les proformas envoyées aux clients.
- **Commandes** — Les commandes des clients, qui réservent le stock.
- **Livraisons** — Les livraisons aux clients, qui sortent du stock.
- **Retours** — Les marchandises rendues par les clients.
- **Factures** — Les factures clients : nos créances.
- **Avoirs** — Les avoirs accordés aux clients.

### Abonnements

Contrats récurrents et facturation périodique.

- **Contrats d'abonnement** — Les services récurrents facturés par période.
- **Factures temporaires** — Les factures générées par période, à vérifier avant de les rendre définitives.
- **Factures définitives** — Les factures d'abonnement émises.

### Point de vente

La vente au comptoir en quelques secondes.

- **Point de vente** — Vendre au comptoir : articles, client, encaissement, ticket.

### Opérations diverses

Dépenses, recettes, transferts et opérations sur comptes de tiers.

- **Dépenses** — Les charges payées par caisse ou banque.
- **Recettes** — Les produits encaissés hors facture.
- **Transferts** — Les mouvements de fonds entre caisses et banques.
- **Opérations clients** — Les écritures directes sur le compte d'un client.
- **Opérations fournisseurs** — Les écritures directes sur le compte d'un fournisseur.
- **Configuration des opérations** — Les natures de dépenses et de recettes et leurs comptes.

### Règlements

Encaissements clients et décaissements fournisseurs.

- **Règlements clients** — Les encaissements des clients et leur affectation aux factures.
- **Règlements fournisseurs** — Les paiements aux fournisseurs et leur affectation aux factures.

### Statistiques

Relevés, états et analyses.

- **Partenaires** — Relevés de compte clients, fournisseurs et commerciaux.
- **Trésorerie** — Relevé d'une banque ou d'une caisse.
- **Articles** — Catalogue, prix et gammes de prix.
- **Stock** — Inventaire valorisé et historique.
- **Achats** — Achats par fournisseur, facture ou article.
- **Ventes** — Ventes par client, facture ou article, avec marge.
- **Règlements** — Encaissements et décaissements par mode.
- **Opérations diverses** — Dépenses, recettes et transferts par nature.

## Correspondance avec l'existant

| Existant (G-Business V 2.0.5) | Proposition |
|---|---|
| Tableau de bord (CA par année et mois, soldes banques/caisses/clients/fournisseurs, échéanciers, impôts et taxes, réductions, stock, ventes, dépenses) | Tableau de bord : mêmes indicateurs, cliquables, avec factures échues et articles sous le seuil |
| Paramétrage (localisation par défaut, Config Génération Manuel/Automatique/Semi-automatique par objet, archivage) | Paramétrage : fiscalité, crédit et stock, numérotation par objet, archivage |
| Partenaires › Clients, Fournisseurs (Identité, Paiement, Livraison ; Gestionnaires ; Corbeille) | Clients et fournisseurs en assistant 3 étapes, solde en direct, relevé, gestionnaires |
| Partenaires › Commerciaux | Commerciaux avec CA et créances de leur portefeuille |
| Trésorerie › Banques (dépôt/vente/achat/régul., RIB), Caisses (billetage, Ouvert/Fermé) | Banques et Mobile Money, caisses avec billetage et écart, relevés |
| Articles › Familles, Unités, Promotions, Articles (gamme de prix, aperçu), Emballages | Catalogue complet, gamme de prix par tranches, fiche article, promotions datées |
| Gestion du stock › Magasins, Inventaire (Ajouter/Retirer, transformation, périmés), Livraison, Historique | Stock par lot (FEFO), entrées, sorties, transformation, inventaire physique, historique avec marge |
| Achats › Demandes de prix → Devis → Commandes → Livraisons → Retours → Factures DOIT → Avoirs | Même chaîne, conversion en un clic, chaîne documentaire visible, contrôles de quantités |
| Ventes › même chaîne (Verrouiller, Joindre un document, Articles, Détail) | Même chaîne + seuil d'endettement, stock disponible, verrouillage, pièces jointes, impression |
| Abonnements › Contrats (Suspension, Reprise, Terminer), Factures temporaires (Générer), Factures définitives | Contrats récurrents, génération des factures de la période, validation en définitives |
| Point de vente (Comptant/Partiel/Crédit, livraison, Alt+L/P/V/M/N) | Caisse tactile : facture, règlement, sortie de stock et ticket en une validation ; mêmes raccourcis |
| Opérations diverses › Dépenses, Recettes, Transferts, Clients, Fournisseurs, Configuration | Mêmes opérations avec brouillon / validation, contrôle du solde minimal, natures configurables |
| Règlements (dépôt compte tiers, facture unique, factures multiples ; effets de commerce ; Invalider) | Encaissement avec répartition automatique sur les factures ouvertes, portefeuille, reçu |
| Statistiques (partenaires, trésorerie, articles, stock, achats, ventes, règlements, OD) | Huit états paramétrables avec export CSV |
| « Mode Expert » (bascule de l'en-tête commune à la plateforme) | Non repris dans ce module : les actions avancées sont dans le menu ••• de chaque ligne. |
