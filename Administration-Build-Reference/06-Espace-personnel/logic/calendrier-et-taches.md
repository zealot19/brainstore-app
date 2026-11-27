# Calendrier

> Espace personnel · écran `calendrier-et-taches` · ancre de l'application : `index.html#perso-calendrier`

## Objectif

Agenda personnel et gestion des tâches (« Calendrier » de l'en-tête).

## Composition de l'écran

- Vue mois (Lun → Dim) avec les tâches par jour ; navigation mois précédent / suivant ; aujourd'hui marqué.
- Liste « Tâches en attente » ; Nouveau (Titre, Priorité : Très basse → Très haute, Date, Heure, Description, Tâche prédéfinie) ; Valider (marquer faite).
- Tâches prédéfinies : modèles réutilisables.

## Règles de gestion

- Une tâche validée n'est plus notifiée.
- Rappel (notification) le jour J à l'heure prévue.

## Implémentation

- Model `Task(user, title, priority 1..5, due_at, description, done_at, is_template)`.

### Front-end

- Route Angular `/perso/perso-calendrier` (ou Next.js `app/perso/perso-calendrier/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Mon profil
- Mène vers : Mon profil
