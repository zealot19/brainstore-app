# G-HR & Payroll — Build reference

Proposition de refonte du module **Ressources humaines & Paie** (BrainStore G-HR&Payroll V 2.0.5), documentée écran par écran pour être construite au fil de l'eau.

**Ouvrir `index.html`** : l'application complète, fonctionnelle sans backend (données de démonstration en mémoire), avec visite guidée, recherche ⌘K et bouton **Spec** sur chaque écran.

## Structure

```
G-HR-Payroll-Build-Reference/
├── index.html                ← prototype complet (autonome)
├── assets/                   ← app.css · data.js (spec + données) · engine.js
├── 01-Tableau-de-bord/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 02-Configuration/
│   ├── screens/   29 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     15 documents
├── 03-Gestion-des-RH/
│   ├── screens/   25 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     13 documents
├── 04-Gestion-de-la-Paie/
│   ├── screens/   6 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     4 documents
├── 05-Rapports/
│   ├── screens/   5 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     5 documents
```

## Menus

### Tableau de bord

Le pouls de l'entreprise en un coup d'œil.

- **Tableau de bord** — Effectifs, masse salariale, paiements et alertes RH du mois en cours.

### Configuration

Les règles du jeu : structure, référentiels et moteur de calcul.

- **Paramétrage** — Les paramètres globaux qui pilotent l'immatriculation, la paie, les congés et les alertes.
- **Départements** — L'organigramme : chaque département peut dépendre d'un département parent.
- **Postes** — Les emplois de l'entreprise, leur catégorie de la grille et leur emploi du temps.
- **Trésorerie** — Banques et caisses depuis lesquelles les salaires et dépenses sont payés.
- **Grades** — Les niveaux hiérarchiques, du plus bas au plus élevé.
- **Partenaires** — Organismes bénéficiaires des retenues : CNPS, impôts, mutuelles, sociétés de mise à disposition.
- **Types de contrat** — CDI, CDD, temporaire, occasionnel, saisonnier : durée et renouvellement.
- **Types de dépense** — Catégories de sorties d'argent liées au personnel et leur compte de charge.
- **Assiettes de salaire** — Les bases de calcul : quels éléments de rémunération entrent dans chaque base.
- **Avantages de salaire** — Les rubriques de gains du bulletin : salaire de base, primes, indemnités, avantages en nature.
- **Retenues sur salaire** — Cotisations, impôts, taxes et remboursements, avec parts salariale et patronale.
- **Permissions** — Absences autorisées et payées (événements familiaux).
- **Emploi du temps** — Plannings de travail hebdomadaires, jusqu'à 4 plages horaires par jour.
- **Barèmes** — Tables par tranches : IRPP, RAV, TDL, indemnités, mutuelle.
- **Réglementations** — Formules de calcul scriptables appelées par les rubriques automatiques.

### Gestion des RH

Du recrutement au départ, tout le cycle de vie du salarié.

- **Personnel** — Le dossier administratif de chaque personne : identité, pièces, contacts, famille.
- **Dossier salarié** — Vue 360° d'un salarié : contrat, carrière, famille, documents, historique.
- **Personnel employé** — Les contrats de travail : classement, rémunération et avantages permanents.
- **Personnel extérieur** — Intérimaires, consultants, sous-traitants, personnel prêté ou détaché.
- **Stagiaires** — Conventions de stage : école, thème, encadreur, gratification.
- **Congés** — Demandes de congé, validation hiérarchique et paiement de l'allocation.
- **Absences** — Absences justifiées ou non, payées ou retenues, imputables ou non sur le congé.
- **Suspensions** — Mises à pied disciplinaires : jours non payés sur un mois donné.
- **Jours non-ouvrables** — Jours fériés et fermetures : exclus du calcul des congés, majorés pour les heures travaillées.
- **Promotions** — Promotions, rétrogradations, intérims, rotations et reclassements.
- **Transferts** — Mutations, affectations et détachements entre agences et départements.
- **Missions** — Ordres de mission, frais et remboursement en caisse ou sur salaire.
- **Formations** — Formations internes et externes, coûts et certifications.

### Gestion de la Paie

Préparer, simuler, valider, clôturer et payer.

- **Éléments de paie** — Attribuer primes et indemnités à un salarié (ou un élément à plusieurs salariés), permanents ou du mois.
- **Prêts / Avances** — Acomptes, avances et prêts remboursés par retenue mensuelle sur salaire.
- **Salaires** — Simuler, contrôler, valider et clôturer la paie du mois. Chaque ligne est un bulletin.
- **Paiements** — Décaissements : salaires, allocations de congé, frais de mission, prêts. Validation par la trésorerie.

### Rapports

Les états officiels, prêts à imprimer et à déclarer.

- **Fiche de présence** — Grille de présence par jour ou par semaine : présences, absences, congés, missions, fériés.
- **Fiche de paie** — Livre de paie : bulletins regroupés par mois, agence, poste, mode de paiement…
- **Fiche des dépenses** — Toutes les dépenses salariales sur une période, par type et par trésorerie.
- **Liste du personnel** — Registre de l'employeur : employés, extérieurs ou stagiaires.
- **Télé-déclaration** — DIPE : Déclaration des Impôts et Prestations des Employés, au format attendu par la CNPS / DGI.

## Conventions transverses

- **Statuts** codés en noir et blanc : pilule pleine = validé/actif · contour = en attente · hachurée = suspendu/en cours · grise = clôturé/annulé.
- **Valider / Invalider** : chaque action n'apparaît que si le statut courant l'autorise ; « Invalider » ramène toujours à l'état précédent ; une période de paie clôturée verrouille toutes les saisies du mois.
- **Actions** : crayon = Modifier ; menu ••• = Détail, actions métier, transitions de statut, Dupliquer, Supprimer ; les formulaires ont aussi un menu Actions.
- **Montants** en XAF, sans décimales, séparateur d'espace. Dates JJ mmm AAAA.
- **Calcul de paie** (valeurs Cameroun paramétrables, à valider avec la loi de finances en vigueur) : CNPS 4,2 % salarial (plafond 750 000), PF 7 %, AT 1,75 %, IRPP par barème annuel après abattement 30 % et 500 000, CAC 10 % de l'IRPP, CFC 1 % / 1,5 %, FNE 1 %, RAV et TDL par barème.
- **Stack cible** : Django + DRF (django-fsm pour les statuts, Celery pour la paie), Angular ou Next.js, PostgreSQL, S3 pour les pièces jointes.
