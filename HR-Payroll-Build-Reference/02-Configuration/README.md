# 02 · Configuration

Les règles du jeu : structure, référentiels et moteur de calcul.

- `screens/` — 29 écrans HTML fonctionnels (liste + formulaires)
- `flow/` — diagrammes de navigation et cycles de vie (`flow.html`, `flow.md`, SVG)
- `logic/` — un document d'implémentation par écran (règles, champs, modèle Django, API)

| Écran | Rôle |
|---|---|
| Paramétrage | Les paramètres globaux qui pilotent l'immatriculation, la paie, les congés et les alertes. |
| Départements | L'organigramme : chaque département peut dépendre d'un département parent. |
| Postes | Les emplois de l'entreprise, leur catégorie de la grille et leur emploi du temps. |
| Trésorerie | Banques et caisses depuis lesquelles les salaires et dépenses sont payés. |
| Grades | Les niveaux hiérarchiques, du plus bas au plus élevé. |
| Partenaires | Organismes bénéficiaires des retenues : CNPS, impôts, mutuelles, sociétés de mise à disposition. |
| Types de contrat | CDI, CDD, temporaire, occasionnel, saisonnier : durée et renouvellement. |
| Types de dépense | Catégories de sorties d'argent liées au personnel et leur compte de charge. |
| Assiettes de salaire | Les bases de calcul : quels éléments de rémunération entrent dans chaque base. |
| Avantages de salaire | Les rubriques de gains du bulletin : salaire de base, primes, indemnités, avantages en nature. |
| Retenues sur salaire | Cotisations, impôts, taxes et remboursements, avec parts salariale et patronale. |
| Permissions | Absences autorisées et payées (événements familiaux). |
| Emploi du temps | Plannings de travail hebdomadaires, jusqu'à 4 plages horaires par jour. |
| Barèmes | Tables par tranches : IRPP, RAV, TDL, indemnités, mutuelle. |
| Réglementations | Formules de calcul scriptables appelées par les rubriques automatiques. |
