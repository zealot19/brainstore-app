# 07 · Trésorerie

Caisses, sessions de vente, dépenses, recettes et transferts.

- `screens/` — 11 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Ma caisse | Ouvrir la session de vente, suivre l'encaissé, compter le billetage et fermer. |
| Journaux de vente | Toutes les sessions de caisse : ouverture, fermeture, clôture, écarts. |
| Demandes d'explication | Les justifications demandées aux caissiers en cas d'écart. |
| Opérations | Dépenses et recettes (tiers, agence, messagerie), frais de route, remboursements et transferts. |
| Caisses et banques | Les caisses de guichet, la caisse centrale, et leurs gestionnaires. |
| Banques | Comptes bancaires et comptes marchands Mobile Money. |
