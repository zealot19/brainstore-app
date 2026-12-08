# 04 · États comptables

Relevé, journal, grand livre, balance, bilan et compte de résultat SYSCOHADA.

- `screens/` — 6 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Relevé de compte | Les mouvements d'un compte avec le solde progressif. |
| Journal | Les écritures d'un journal, ligne à ligne, avec leurs totaux. |
| Grand livre | Tous les mouvements, compte par compte, avec soldes progressifs. |
| Balance | Balance à six colonnes : ouverture, mouvements, clôture. |
| Bilan | Actif et passif au format SYSCOHADA révisé. |
| Compte de résultat | Produits, charges et soldes intermédiaires de gestion. |
