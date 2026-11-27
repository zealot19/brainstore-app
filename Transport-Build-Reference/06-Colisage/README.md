# 06 · Colisage

Le courrier et les colis : de l'enregistrement à la livraison.

- `screens/` — 5 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Colis | Enregistrer un envoi, puis suivre son voyage jusqu'à la livraison. |
| Expédition | Charger les colis en attente dans un voyage. |
| Réception | Pointer les colis arrivés : complets, perdus ou endommagés. |
| Livraison | Retrouver un colis et le remettre au destinataire. |
