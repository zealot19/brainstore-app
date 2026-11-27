# 02 · Configuration

L'identité de l'entreprise, ses agences, ses devises et ses modèles de documents.

- `screens/` — 7 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Paramétrage | Les informations légales de l'entreprise, utilisées sur tous les documents, et les règles de sécurité. |
| Devises | Les monnaies utilisées et leur taux de conversion vers la devise locale. |
| Agences | Les sites de l'entreprise. Chaque utilisateur est rattaché à une ou plusieurs agences. |
| Modèles de documents | Les gabarits d'impression de chaque module : en-têtes, pieds de page, tickets, bulletins, factures. |
