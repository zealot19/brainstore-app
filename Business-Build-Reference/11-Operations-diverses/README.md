# 11 · Opérations diverses

Dépenses, recettes, transferts et opérations sur comptes de tiers.

- `screens/` — 12 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Dépenses | Les charges payées par caisse ou banque. |
| Recettes | Les produits encaissés hors facture. |
| Transferts | Les mouvements de fonds entre caisses et banques. |
| Opérations clients | Les écritures directes sur le compte d'un client. |
| Opérations fournisseurs | Les écritures directes sur le compte d'un fournisseur. |
| Configuration des opérations | Les natures de dépenses et de recettes et leurs comptes. |
