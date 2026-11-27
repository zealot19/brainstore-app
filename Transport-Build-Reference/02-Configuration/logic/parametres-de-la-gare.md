# Paramétrage

> Configuration · écran `parametres-de-la-gare` · ancre de l'application : `index.html#conf-parametrage`

## Objectif

Paramètres globaux du module (une ligne par société).

## Composition de l'écran



## Paramètres

### Numérotation

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Format n° billet | `fmtRes` | text | %a%n/%y |
| Taille n° billet | `tailleRes` | number | 5 |
| Dernier n° billet | `dernierRes` | number | 27706 |
| Format n° bagage | `fmtBag` | text | %a%n/%y |
| Dernier n° bagage | `dernierBag` | number | 27642 |
| Format n° colis | `fmtCol` | text | %a%n/%y |
| Dernier n° colis | `dernierCol` | number | 27647 |
| Format n° voyage | `fmtVoy` | text | %a%n/%y |
| Dernier n° voyage | `dernierVoy` | number | 1067 |
| Format n° client | `fmtCli` | text | CLT-%n |
| Format n° session | `fmtSes` | text | SESS%n/%y |
| Format n° demande d'explication | `fmtDem` | text | DEM%n/%y |

### Fidélité

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Programme de fidélité | `fidelite` | toggle | Oui |
| Points par aller simple | `pointsAS` | number | 2 |
| Points par aller-retour | `pointsAR` | number | 5 |
| Points pour un cadeau | `pointsMax` | number | 100 |
| Cadeau offert | `cadeau` | text | Billet aller simple offert |

### Archivage

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Archivage automatique | `archivage` | toggle | Oui |
| Délai voyages (jours) | `delaiVoy` | number | 90 |
| Délai billets (jours) | `delaiRes` | number | 90 |
| Délai bagages (jours) | `delaiBag` | number | 90 |
| Délai colis (jours) | `delaiCol` | number | 180 |

### Comptes comptables (G-Accounting)

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Recette billets | `cptReservation` | text | 7061 |
| Recette bagages | `cptBagage` | text | 7062 |
| Recette colis | `cptColis` | text | 7063 |
| Recette brute tiers | `cptRecetteTiers` | text | 4011 |
| Commission | `cptCommission` | text | 6324 |
| Retenue | `cptRetenue` | text | 7068 |
| Excédent de caisse | `cptExcedent` | text | 7581 |
| Manquant de caisse | `cptManquant` | text | 6581 |

### Caisse

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Libellé ouverture | `libOuverture` | text | Ouverture de caisse |
| Libellé fermeture | `libFermeture` | text | Fermeture de caisse |
| Excédent toléré (XAF) | `excedentMax` | number | 2000 |
| Manquant toléré (XAF) | `manquantMax` | number | 2000 |
| Délai de réponse (h) | `delaiReponse` | number | 48 |
| Demandes max avant blocage de la caisse | `maxDemandes` | number | 3 |

### Vente

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Impression automatique du ticket | `impressionAuto` | toggle | Oui |
| SMS automatique au client | `smsAuto` | toggle | Non |
| Retard toléré (min) | `retardMinutes` | number | 15 |
| Libération des sièges non payés (min avant départ) | `liberationMinutes` | number | 30 |
| Réservations sans paiement par voyage | `reservationsMax` | number | 5 |
| Frais de transit par défaut (XAF) | `transitDefaut` | number | 500 |
| Franchise bagage (kg) | `bagageGratuitKg` | number | 20 |
| Contrôle avant départ obligatoire | `controleObligatoire` | toggle | Oui |
| Taux de TVA messagerie (%) | `tvaMessagerie` | number | 19.25 |

## Règles de gestion

- Format de numéro : doit contenir %n.
- Dernier numéro ≥ plus grand numéro existant.
- Les comptes doivent exister dans G-Accounting.
- Une caisse dont le nombre de demandes d'explication en attente atteint le maximum ne peut plus être ouverte.

## Implémentation

- Model `BookingSettings` 1-1 société, versionné.

### Front-end

- Route Angular `/conf/conf-parametrage` (ou Next.js `app/conf/conf-parametrage/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : menu
- Mène vers : Journaux de vente, Fidélité
