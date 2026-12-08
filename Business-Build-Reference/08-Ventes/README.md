# 08 · Ventes

Du devis à la facture client et à l'avoir.

- `screens/` — 14 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Demandes de prix | Les demandes de prix reçues des clients. |
| Devis | Les proformas envoyées aux clients. |
| Commandes | Les commandes des clients, qui réservent le stock. |
| Livraisons | Les livraisons aux clients, qui sortent du stock. |
| Retours | Les marchandises rendues par les clients. |
| Factures | Les factures clients : nos créances. |
| Avoirs | Les avoirs accordés aux clients. |
