# 05 · Surveillance

Tracer chaque action, la répliquer entre sites, et l'auditer.

- `screens/` — 4 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Déclencheurs | Les actions à tracer dans l'Historique et à répliquer vers les autres sites. |
| Historique | Toutes les actions tracées : qui, quand, sur quel site, avec la requête et la réponse. |
| Réplication | Synchroniser les données de ce site avec le serveur central. |
