# Dossier salarié

> Gestion des RH · écran `dossier-individuel-salarie` · ancre de l'application : `index.html#rh-dossier`

## Objectif

Page de détail ouverte depuis Personnel ou Personnel employé.

## Composition de l'écran

- En-tête : avatar, nom, matricule, poste, statut.
- Onglets segmentés : Aperçu · Expériences · Études · Enfants · Documents · Historique.
- Chaque onglet liste ses éléments avec Ajouter / Supprimer en ligne.

## Règles de gestion

- Ajout d'enfant met à jour le nombre d'enfants (utilisé pour les allocations familiales CNPS).
- L'historique agrège contrats, promotions, transferts, congés, absences, missions et formations par date décroissante.

## Implémentation

- GET /api/hr/persons/{id}/timeline renvoie les événements fusionnés et triés.

### Front-end

- Route Angular `/rh/rh-dossier` (ou Next.js `app/rh/rh-dossier/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Personnel, Personnel employé
- Mène vers : Personnel, Personnel employé, Salaires
