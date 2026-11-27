# 09 · Statistique

Les états d'activité, financiers et fiscaux.

- `screens/` — 11 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Voyages | Voyages réalisés, remplissage et recette par voyage. |
| Billets | Billets vendus par trajet, caisse et mode de paiement. |
| Bagages | Bagages enregistrés et recettes associées. |
| Colisage | Colis par destination et statut, délais de livraison. |
| Recettes | Toutes les recettes : billets, bagages, colis, recettes diverses. |
| Dépenses | Toutes les dépenses : frais de route, tiers, agence, messagerie, remboursements. |
| Flux de trésorerie | Entrées, sorties et solde par caisse et banque. |
| Journaux de vente | Sessions de caisse, écarts, excédents et manquants. |
| État récapitulatif | Synthèse par jour, trajet, véhicule ou catégorie. |
| Analyse financière | Rentabilité par véhicule et par partenaire : recette, frais, commission, reversement. |
| État fiscal | Chiffre d'affaires et TVA collectée, à partir des ventes réelles. |
