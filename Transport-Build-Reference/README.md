# Brainstore G-Booking (Transport) — Build reference

Proposition de refonte du module **G-Booking V 2.0.4** (transport interurbain de voyageurs, bagages et colis), documentée écran par écran.

**Ouvrir `index.html`** : l'application complète, fonctionnelle sans backend (données de démonstration en mémoire : une gare de Bertoua, 12 véhicules, 9 lignes, 16 jours de voyages), avec visite guidée, recherche ⌘K et bouton **Spec** sur chaque écran.

Spécification backend et base de données : **`TRANSPORT-BACKEND-DATABASE-SPEC.md`**.

## Structure

```
Transport-Build-Reference/
├── index.html                ← prototype complet (autonome)
├── assets/                   ← app.css · data.js (spec + données) · engine.js
├── 01-Tableau-de-bord/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 02-Configuration/
│   ├── screens/   31 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     16 documents
├── 03-Voyages/
│   ├── screens/   5 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     3 documents
├── 04-Billetterie/
│   ├── screens/   5 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     3 documents
├── 05-Bagages/
│   ├── screens/   3 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     2 documents
├── 06-Colisage/
│   ├── screens/   5 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     4 documents
├── 07-Tresorerie/
│   ├── screens/   11 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     6 documents
├── 08-Communication/
│   ├── screens/   8 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     5 documents
├── 09-Statistique/
│   ├── screens/   11 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     11 documents
```

## Menus

### Tableau de bord

Les départs du jour, le remplissage et l'activité de la gare.

- **Tableau de bord** — Départs du jour, remplissage, recettes, colis en transit.

### Configuration

La flotte, le réseau, les prix et les règles de la gare.

- **Paramétrage** — Numérotation, fidélité, archivage, comptes comptables, règles de caisse et de vente.
- **Plans des bus** — La disposition des sièges de chaque modèle de bus.
- **Stations** — Les gares et points d'arrêt du réseau.
- **Partenaires** — Les propriétaires des véhicules exploités (flotte propre, sous-traitants).
- **Véhicules** — La flotte : immatriculation, plan de bus, propriétaire et état.
- **Documents** — Carte grise, assurance, visite technique, carte bleue, patente : dates d'expiration.
- **Pannes** — Diagnostics et dépannages des véhicules.
- **Personnels navigants** — Chauffeurs, convoyeurs et coursiers affectés aux voyages.
- **Catégories tarifaires** — Les classes de service : Classique, VIP…
- **Natures des colis** — La nature du contenu déclaré à l'expédition.
- **Types de colis et bagages** — Les catégories de colis et de bagages, avec leur fourchette de prix.
- **Trajets** — Les lignes : station de départ, d'arrivée et escales.
- **Tarification** — Le prix d'un billet par trajet, destination, catégorie et type de voyage.
- **Commissions** — La part de la compagnie sur la recette des véhicules des partenaires.
- **Frais de route** — Les frais versés à l'équipage au départ : carburant, ration, rabatteur, péage.
- **Types d'opération** — Les natures de dépenses et de recettes de caisse, par groupe.

### Voyages

Programmer, contrôler, faire partir et clôturer les voyages.

- **Planification** — La grille horaire hebdomadaire à partir de laquelle les voyages sont générés.
- **Voyages** — Créer, modifier, démarrer, retarder, suspendre, annuler et clôturer les voyages.
- **Contrôle avant départ** — La check-list de sécurité du chauffeur et du véhicule avant chaque départ.

### Billetterie

Vendre, modifier et suivre les billets, et fidéliser les voyageurs.

- **Vente de billets** — Le guichet : choisir le voyage, le siège, le voyageur, encaisser et imprimer.
- **Billets** — Tous les billets : modifier, changer de voyage, annuler, rembourser, réimprimer.
- **Fidélité** — Les voyageurs, leurs points et leurs cadeaux.

### Bagages

Enregistrer les bagages en soute et les remettre à l'arrivée.

- **Bagages** — Enregistrement, chargement et retrait des bagages en soute.
- **Retrait des bagages** — Retrouver un bagage par son ticket et le remettre au voyageur.

### Colisage

Le courrier et les colis : de l'enregistrement à la livraison.

- **Colis** — Enregistrer un envoi, puis suivre son voyage jusqu'à la livraison.
- **Expédition** — Charger les colis en attente dans un voyage.
- **Réception** — Pointer les colis arrivés : complets, perdus ou endommagés.
- **Livraison** — Retrouver un colis et le remettre au destinataire.

### Trésorerie

Caisses, sessions de vente, dépenses, recettes et transferts.

- **Ma caisse** — Ouvrir la session de vente, suivre l'encaissé, compter le billetage et fermer.
- **Journaux de vente** — Toutes les sessions de caisse : ouverture, fermeture, clôture, écarts.
- **Demandes d'explication** — Les justifications demandées aux caissiers en cas d'écart.
- **Opérations** — Dépenses et recettes (tiers, agence, messagerie), frais de route, remboursements et transferts.
- **Caisses et banques** — Les caisses de guichet, la caisse centrale, et leurs gestionnaires.
- **Banques** — Comptes bancaires et comptes marchands Mobile Money.

### Communication

Les SMS aux voyageurs, expéditeurs et équipages.

- **Envoi de SMS** — Écrire à un contact ou à une liste de diffusion.
- **Historique SMS** — Tous les SMS envoyés, automatiques ou manuels, et leurs statuts.
- **SMS prédéfinis** — Les modèles de messages, dont les SMS automatiques.
- **Listes de diffusion** — Des groupes de destinataires dynamiques ou manuels.
- **Compte SMS** — Le crédit SMS et ses recharges.

### Statistique

Les états d'activité, financiers et fiscaux.

- **Voyages** — Voyages réalisés, remplissage et recette par voyage.
- **Billets** — Billets vendus par trajet, caisse et mode de paiement.
- **Bagages** — Bagages enregistrés et recettes associées.
- **Colisage** — Colis par destination et statut, délais de livraison.
- **Recettes** — Toutes les recettes : billets, bagages, colis, recettes diverses.
- **Dépenses** — Toutes les dépenses : frais de route, tiers, agence, messagerie, remboursements.
- **Flux de trésorerie** — Entrées, sorties et solde par caisse et banque.
- **Journaux de vente** — Sessions de caisse, écarts, excédents et manquants.
- **État récapitulatif** — Synthèse par jour, trajet, véhicule ou catégorie.
- **Analyse financière** — Rentabilité par véhicule et par partenaire : recette, frais, commission, reversement.
- **État fiscal** — Chiffre d'affaires et TVA collectée, à partir des ventes réelles.

## Correspondance avec l'existant

| Existant (G-Booking V 2.0.4) | Proposition |
|---|---|
| Tableau de bord (cartes de voyages, graphiques mensuels) | Tableau de bord : tableau des départs du jour, recette 14 jours, billetterie par trajet, alertes |
| Configuration › Paramétrage (numérotation, fidélité, archivage, codes, caisse) | Configuration › Paramétrage (mêmes sections + règles de vente) |
| Configuration › Plan des bus (liste « Numéro des sièges ») | Plans des bus : éditeur graphique (siège, allée, chauffeur, porte) |
| Configuration › Stations, Partenaires, Véhicules, Documents, Pannes, Personnels, Catégories tarifaires, Natures et Types de colis, Trajets, Tarification, Commissions, Frais de route, Types d'opération | Configuration (même découpage, règles par critères avec priorité) |
| Configuration › Planification | Voyages › Planification + action « Générer les voyages » |
| Voyages : modes Création, Édition, Arrêts, Afficher tout ; statuts attente / démarré / arrivé / annulé / suspendu | Voyages : une liste filtrée par statut, cycle de vie complet, bilan, manifeste, transbordement, retardataires, libération des sièges |
| Voyages : mode Contrôle | Voyages › Contrôle avant départ (verdict bloquant) |
| Réservations : Création | Billetterie › Vente de billets (guichet avec plan de salle) |
| Réservations : Édition, Retour, Afficher tout, Annulation | Billetterie › Billets (encaisser, embarquer, non-partant, annuler, rembourser, changer de voyage, réimprimer) |
| Réservations : Fidélité | Billetterie › Fidélité |
| Bagages : Création, Édition, Afficher tout / Retrait | Bagages › Bagages / Retrait des bagages |
| Colisage : Création, Édition, Afficher tout / Expédition / Réception / Livraison | Colisage › Colis / Expédition / Réception / Livraison |
| Trésorerie › Banques, Caisses | Trésorerie › Banques, Caisses et banques |
| Trésorerie › Ouverture/Fermeture, Journaux de vente | Trésorerie › Ma caisse (session + billetage) / Journaux de vente |
| Trésorerie › Demandes d'explication | Trésorerie › Demandes d'explication (création automatique sur écart) |
| Trésorerie › Dépenses / Recettes tiers, agence, messagerie, Frais de route, Remboursements, Transferts (9 écrans) | Trésorerie › Opérations (un écran filtré par groupe, valider / invalider) |
| Communication › Comptes SMS, SMS prédéfinis, Listes de diffusion, Envoi SMS, Campagnes, Historique | Communication (même découpage, campagnes dans l'historique) |
| Statistique (11 états) | Statistique (11 états, export CSV) |
| Mode Expert › Retraitement / Génération des données, privilège « Mode Fictif/Réel » | **Non repris.** La proposition tient une seule comptabilité : tous les états, dont l'état fiscal, sont calculés sur les opérations réelles validées. |
