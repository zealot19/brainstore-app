# Éléments de paie

> Gestion de la Paie · écran `attribution-des-elements-de-paie` · ancre de l'application : `index.html#paie-elements`

## Objectif

Saisie des éléments variables et permanents qui alimentent le bulletin.

## Composition de l'écran

- Mode d'attribution : Par personnel (un salarié, plusieurs éléments) / Par élément (un élément, plusieurs salariés).
- Type d'élément : Permanent (reconduit) / Variable (pour un mois donné : Mois + Année).
- Double liste : à gauche les choix disponibles (cases à cocher), à droite les éléments attribués avec montant éditable. Boutons › ‹ » « pour déplacer.
- « Modifier tout » applique un montant à toutes les lignes.

## Règles de gestion

- Seules les rubriques à attribution Manuelle sont proposées.
- Variable ⇒ ne concerne que le mois choisi ; une période clôturée est en lecture seule.
- Montant > 0 requis pour enregistrer.

## Implémentation

- Model `PayItemAssignment(contract, allowance, amount, kind permanent|variable, period null)`.
- POST /api/payroll/assignments/bulk {mode, kind, period, rows:[...]}.

### Front-end

- Route Angular `/paie/paie-elements` (ou Next.js `app/paie/paie-elements/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Avantages de salaire, Personnel employé, Salaires
- Mène vers : Avantages de salaire, Salaires
