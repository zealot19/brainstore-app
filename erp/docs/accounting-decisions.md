# G-Accounting — décisions de construction

Source : `Accounting-Build-Reference` (README, `ACCOUNTING-BACKEND-DATABASE-SPEC.md`, écrans et logique du prototype).
Règle appliquée quand les écrans et la spécification divergent : l'option la plus conforme à un logiciel moderne.

## Architecture

- Une seule application Django `apps.accounting` (au lieu des six apps `acc_*` de la spec) : même découpage que G-HR
  (modèles, services, imports, états, écrans, vues). URL de base `/comptabilite/`, module `ACCOUNTING`.
- Pas de Celery ni de vues matérialisées : clôture et imports s'exécutent dans une transaction ; les états sont calculés à
  la demande (volumes cibles : quelques dizaines de milliers d'écritures par an).
- Garanties « base de données » (§8.3) portées par le modèle, valables quel que soit le chemin d'écriture :
  contrainte CHECK sur les lignes (débit ou crédit, positif, jamais les deux) ; une écriture ne peut être enregistrée
  « Validée » que si elle est équilibrée et compte au moins deux lignes ; les lignes d'une écriture validée ou d'un exercice
  clôturé ne peuvent être ni modifiées ni supprimées.

## Choix fonctionnels

| Sujet | Écran / spec | Choix |
|---|---|---|
| Mode Réel / Fictif / Double, Mode Expert | Existant | **Non repris** (annexe D) : une seule comptabilité. |
| « Équilibre obligatoire » (Paramétrage) | Interrupteur | Affiché mais verrouillé sur Oui : la spec le garantit en base, un interrupteur inopérant serait trompeur. |
| « Date hors exercice ouvert » | Interrupteur | Non = saisie manuelle dans l'exercice courant uniquement ; Oui = tout exercice en cours. Jamais dans un exercice clôturé. Les imports et contre-passations acceptent tout exercice en cours. |
| Modifier une écriture validée | Interrupteur | Si autorisé : invalidation automatique + revalidation dans la même transaction (tout ou rien), tracées. |
| Gestionnaires de journaux / modèles | « seuls les gestionnaires » | Liste vide = ouvert à tous les comptables ; liste renseignée = gestionnaires + privilège « Tous les journaux ». |
| Pièces attendues d'un modèle | Texte | Renseigné ⇒ une pièce jointe est exigée pour valider. Les modèles livrés citent leurs pièces dans la description (pas de blocage par défaut, point ouvert §16.5-3). |
| Soldes initiaux de reprise | Champ du compte | Comptés sur le **premier** exercice seulement ; ensuite les à-nouveaux prennent le relais (pas de double compte). |
| Réouverture d'un exercice | Spec | Supprime la détermination du résultat et les à-nouveaux générés si l'exercice suivant n'a pas d'autre écriture validée ; l'exercice suivant est conservé. |
| Idempotence des imports | Hash de la source | Hash exact **et** refus de toute période qui chevauche une transaction existante (même module, même type, même agence ou « toutes ») : empêche le double comptage par recouvrement de dates. |
| G-Business | Assistant | Proposé mais grisé « non installé » : le module n'existe pas encore. |
| Opérations invalidées de G-Booking | — | Importées à leur date ; leur contre-passation les annule à la sienne (pas de réécriture d'un mois déjà importé). |
| Paiements G-HR | « D 4221 · C 5211 » | Une écriture par paiement (traçabilité par n° de pièce) ; les salaires sont agrégés par mois et par agence. |
| Bilan / compte de résultat | Grille partielle (annexe C) | Grille SYSCOHADA complète par plus long préfixe : chaque compte final des classes 1 à 8 tombe dans exactement une ligne, d'où un bilan toujours équilibré (contrôle affiché). |
| Exercice de départ | — | `enable_accounting` crée l'exercice civil en cours s'il n'en existe aucun (indispensable pour saisir). |

## Données de référence (aucune donnée de société)

`enable_accounting` sème : plan SYSCOHADA révisé (classes, comptes principaux, divisionnaires et sous-comptes usuels du
transport) avec des intitulés génériques — pas de banque ni de ville ; journaux AN, CLO (système), ACH, VTE, BKG, BQ, MM,
CAI, PAIE, OD ; modèles CARBU, FACT, REGF, ENCC, VERS, DOTA, TVA, AFFR ; correspondances d'import par défaut. Les comptes
bancaires propres à la société (ex. 5211 « Banque X ») se créent dans le Plan comptable avant la première écriture.

## Compatibilité des droits

Les codes de fonction reprennent ceux de G-Accounting 1.0.6 (`plan_comptable`, `journaux`, `ecritures`,
`etats_financiers`) pour que les profils existants (COMPTABLE, DAF…) gardent leurs droits ; `exercices`, `modeles`,
`transactions`, `parametrage`, `tableau_de_bord` sont nouveaux. La fonction « Clôture » de l'existant est remplacée par le
privilège « Clôturer » des Exercices.

## Points ouverts (spec §16.5) non traités

Seuil « quatre yeux », lettrage / rapprochement bancaire, export DSF, axes analytiques, export PDF/XLSX (CSV et impression
navigateur disponibles), instantanés PDF à la clôture (un instantané JSON de la balance est conservé).

## Corrections du rapport QA (28/11/2026)

| Réf. | Correction |
|---|---|
| ACC-01 | Le tableau de bord applique un **arrêté unique** (aujourd'hui, borné à l'exercice) à toutes ses tuiles, au graphique et aux alertes ; les écritures validées postérieures sont comptées à part et signalées. Les liens vers les états passent cette date. |
| ACC-02 | Pied des feuilles sur mobile : actions sur plusieurs lignes, action principale pleine largeur, raccourcis clavier masqués. Lignes de l'éditeur d'écriture en cartes (compte, libellé, débit / crédit). |
| C-01 | « Trésorerie nette » = soldes débiteurs − découverts ; le découvert est affiché et alerté (classé en trésorerie-passif au bilan). |
| C-02 | Un montant négatif n'est plus converti : la ligne est refusée (« Montant négatif : saisissez un montant positif dans l'autre colonne »), à l'écran et côté serveur. |
| C-03 | Clôture : refusée si un exercice antérieur est encore ouvert ; avant la date de fin, clôture anticipée à confirmer explicitement (case à cocher + contrôle serveur). |
| C-04 | Saisie libre d'un compte : résolution automatique seulement si un seul compte correspond ; sinon la liste des correspondances est proposée. |
| Écart « exercice par état » | Sélecteur d'exercice dans les paramètres des états (remplit les dates) : plus besoin de changer l'exercice courant. |
