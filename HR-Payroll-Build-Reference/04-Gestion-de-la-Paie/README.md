# 04 · Gestion de la Paie

Préparer, simuler, valider, clôturer et payer.

- `screens/` — 6 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Éléments de paie | Attribuer primes et indemnités à un salarié (ou un élément à plusieurs salariés), permanents ou du mois. |
| Prêts / Avances | Acomptes, avances et prêts remboursés par retenue mensuelle sur salaire. |
| Salaires | Simuler, contrôler, valider et clôturer la paie du mois. Chaque ligne est un bulletin. |
| Paiements | Décaissements : salaires, allocations de congé, frais de mission, prêts. Validation par la trésorerie. |
