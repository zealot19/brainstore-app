# Paramétrage

> Configuration · écran `parametres-globaux-du-module` · ancre de l'application : `index.html#conf-parametrage`

## Objectif

Écran singleton (une seule ligne `Parametre` par société) regroupant les constantes du module.

## Composition de l'écran

- Navigation latérale par section (ancres).
- Listes groupées style réglages iOS : libellé à gauche, contrôle à droite.
- Bouton Enregistrer actif seulement quand une valeur a changé ; Réinitialiser restaure la dernière version enregistrée.

## Paramètres

### Immatriculation des employés

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Mode d'attribution | `modeMat` | seg | Automatique |
| Format du numéro | `formatMat` | text | MAT{0000} |
| Taille du numéro | `tailleMat` | number | 4 |
| Dernier numéro attribué | `dernierMat` | number | 662 |

### Sécurité sociale employeur

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| N° CNPS employeur | `cnpsEmployeur` | text | 041-1234567-K |
| Date d'immatriculation | `cnpsDate` | date | 2006-03-01 |
| Centre d'enregistrement | `cnpsCentre` | text | CNPS Douala Bonanjo |

### Paramètres salaire

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Premier jour de la période | `premierJour` | number | 1 |
| Plafond cotisable (XAF) | `plafond` | number | 750000 |
| 13e mois | `mois13` | toggle | Non |
| Salaire de base automatique (grille) | `salaireAuto` | toggle | Oui |
| Utiliser la grille salariale | `grille` | toggle | Oui |

### Majoration des heures supplémentaires

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Jours non ouvrables (%) | `majNonOuvr` | number | 50 |
| Dimanches (%) | `majDimanche` | number | 40 |
| Heures de nuit (%) | `majNuit` | number | 50 |
| Plage de nuit | `plageNuit` | text | 22h00-06h00 |

### Congé annuel

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Mois de référence | `moisRef` | select | Janvier |
| Droit au congé (jours / mois) | `droitConge` | number | 1.5 |
| Début de jouissance (mois) | `debutJouiss` | number | 12 |
| Allocation (%) | `allocCongePct` | number | 100 |

### Paramètres rapport

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Absences | `repAbs` | toggle | Oui |
| Congés | `repConges` | toggle | Oui |
| Missions | `repMissions` | toggle | Oui |
| Formations | `repFormations` | toggle | Non |
| Jours non ouvrables | `repNonOuvr` | toggle | Oui |

### Notifications

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Fin de contrat (jours) | `nFinContrat` | number | 30 |
| Fin d'essai (jours) | `nFinEssai` | number | 15 |
| Anniversaire (jours) | `nAnniv` | number | 3 |
| Expiration documents (jours) | `nExpDoc` | number | 30 |
| Départ en congé (jours) | `nDepartConge` | number | 7 |
| Départ retraite (mois) | `nRetraite` | number | 6 |
| Avancement d'échelon (jours) | `nEchelon` | number | 30 |
| Délai avancement d'échelon (ans) | `delaiEchelon` | number | 2 |
| Âge de la retraite (ans) | `ageRetraite` | number | 60 |

## Règles de gestion

- Taille du numéro ∈ [3,8]. Dernier numéro ≥ plus grand matricule existant.
- Plafond > 0. Allocation (%) ∈ [0,100].
- Changer le mode d'immatriculation n'affecte pas les matricules existants.

## Implémentation

- Model `HrSettings(company FK unique, ...)` + historique `HrSettingsVersion` (JSON diff, user, date).
- Le générateur de matricule : format.replace('{0000}', str(dernier+1).zfill(taille)) dans une transaction `select_for_update`.
- Les paramètres sont lus par le moteur de paie au début de chaque simulation et figés dans le lot de paie (snapshot).

### Front-end

- Route Angular `/conf/conf-parametrage` (ou Next.js `app/conf/conf-parametrage/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Tableau de bord, Salaires, Congés
