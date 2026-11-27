# 04 · Client de messagerie

Les serveurs et comptes e-mail utilisés par l'ERP.

- `screens/` — 4 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Serveurs | Les serveurs de réception (IMAP / POP) et d'envoi (SMTP) utilisés par l'ERP. |
| Comptes e-mail | Les boîtes aux lettres reliées aux utilisateurs pour envoyer et recevoir depuis l'ERP. |
