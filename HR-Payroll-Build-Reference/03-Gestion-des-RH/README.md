# 03 · Gestion des RH

Du recrutement au départ, tout le cycle de vie du salarié.

- `screens/` — 25 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Personnel | Le dossier administratif de chaque personne : identité, pièces, contacts, famille. |
| Dossier salarié | Vue 360° d'un salarié : contrat, carrière, famille, documents, historique. |
| Personnel employé | Les contrats de travail : classement, rémunération et avantages permanents. |
| Personnel extérieur | Intérimaires, consultants, sous-traitants, personnel prêté ou détaché. |
| Stagiaires | Conventions de stage : école, thème, encadreur, gratification. |
| Congés | Demandes de congé, validation hiérarchique et paiement de l'allocation. |
| Absences | Absences justifiées ou non, payées ou retenues, imputables ou non sur le congé. |
| Suspensions | Mises à pied disciplinaires : jours non payés sur un mois donné. |
| Jours non-ouvrables | Jours fériés et fermetures : exclus du calcul des congés, majorés pour les heures travaillées. |
| Promotions | Promotions, rétrogradations, intérims, rotations et reclassements. |
| Transferts | Mutations, affectations et détachements entre agences et départements. |
| Missions | Ordres de mission, frais et remboursement en caisse ou sur salaire. |
| Formations | Formations internes et externes, coûts et certifications. |
