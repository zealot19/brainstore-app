# 02 · Configuration

La flotte, le réseau, les prix et les règles de la gare.

- `screens/` — 31 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Paramétrage | Numérotation, fidélité, archivage, comptes comptables, règles de caisse et de vente. |
| Plans des bus | La disposition des sièges de chaque modèle de bus. |
| Stations | Les gares et points d'arrêt du réseau. |
| Partenaires | Les propriétaires des véhicules exploités (flotte propre, sous-traitants). |
| Véhicules | La flotte : immatriculation, plan de bus, propriétaire et état. |
| Documents | Carte grise, assurance, visite technique, carte bleue, patente : dates d'expiration. |
| Pannes | Diagnostics et dépannages des véhicules. |
| Personnels navigants | Chauffeurs, convoyeurs et coursiers affectés aux voyages. |
| Catégories tarifaires | Les classes de service : Classique, VIP… |
| Natures des colis | La nature du contenu déclaré à l'expédition. |
| Types de colis et bagages | Les catégories de colis et de bagages, avec leur fourchette de prix. |
| Trajets | Les lignes : station de départ, d'arrivée et escales. |
| Tarification | Le prix d'un billet par trajet, destination, catégorie et type de voyage. |
| Commissions | La part de la compagnie sur la recette des véhicules des partenaires. |
| Frais de route | Les frais versés à l'équipage au départ : carburant, ration, rabatteur, péage. |
| Types d'opération | Les natures de dépenses et de recettes de caisse, par groupe. |
