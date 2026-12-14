---
titre: Equilibra · Comptabilité
sous-titre: Manuel utilisateur
accroche: Préparer les journaux, saisir des écritures, importer les modules métier et contrôler les états sur la bonne période.
roles: Comptable, responsable comptable et direction autorisée à consulter les états
version: 1.1
date: 14 décembre 2026
---

# Se repérer dans la comptabilité

## Distinguer les objets

Lisez le manuel 01 pour les listes, les feuilles et les droits. Les opérations commerciales et salariales restent dans leurs modules d'origine. Le comptable les importe en lots, examine les écritures et les valide.

| Objet | Signification |
|---|---|
| Exercice | Période annuelle de travail comptable. |
| Compte | Rubrique du plan comptable recevant les montants. |
| Journal | Classement et règles des écritures. |
| Opération / écriture | En-tête, lignes de débit et crédit, puis état de validation. |
| Transaction / lot | Ensemble d'écritures issues d'un import. |
| État financier | Restitution calculée à partir des écritures retenues par ses filtres. |

**Attention :** une écriture équilibrée n'est pas forcément correctement imputée. Une facture payée dans un module métier n'est pas automatiquement une écriture comptable validée.

# Configurer avant de saisir

## Vérifier l'exercice et les paramètres

1. Ouvrez **Configurations › Exercices**.
2. Vérifiez les dates et l'état de l'exercice de travail.
3. Ouvrez **Configurations › Paramétrage**.
4. Contrôlez l'exercice courant, les règles de numérotation et les règles de saisie.
5. Vérifiez si les imports sont validés automatiquement ou doivent être contrôlés après création.
6. Faites confirmer ces choix par le responsable comptable.

**Résultat :** les écritures et les rapports sont rattachés à l'exercice attendu.

**En cas de problème :** un exercice ou journal fermé peut empêcher une écriture. Ne changez pas sa date pour la faire entrer dans un autre exercice sans décision comptable.

## Contrôler le plan comptable

1. Ouvrez **Configurations › Plan comptable**.
2. Recherchez le numéro ou le libellé du compte.
3. Vérifiez son état et son niveau dans le plan.
4. Si un nouveau sous-compte est nécessaire, utilisez **Nouveau** avec le droit prévu.
5. Vérifiez sa désignation, son rattachement et sa possibilité d'imputation.
6. Enregistrez puis contrôlez le résultat.

**Avant de commencer :** l'organisation de votre plan et les comptes à utiliser doivent être validés par le responsable comptable. Selon le paramétrage, seuls les comptes finaux sont imputables.

## Vérifier les journaux et modèles de saisie

1. Ouvrez **Configurations › Journaux comptables**.
2. Vérifiez le code, le statut et les règles du journal voulu.
3. Contrôlez ses utilisateurs autorisés si le journal est limité.
4. Dans **Modèles de saisie**, examinez les écritures types disponibles.
5. Vérifiez les comptes et contraintes d'un modèle avant de l'utiliser.

**Résultat :** un journal ouvert et autorisé peut être utilisé dans une saisie ou un import compatible.

**En cas de problème :** une règle de journal peut exiger certaines familles de comptes. Si une écriture est refusée, faites vérifier l'imputation et le journal ; ne retirez pas une règle pour forcer une validation.

# Saisir et contrôler les opérations

## Créer une écriture manuelle

1. Ouvrez **Saisies comptables › Opérations**.
2. Cliquez sur **Nouveau**.
3. Choisissez l'agence, le journal et la date.
4. Saisissez un libellé permettant de retrouver la pièce.
5. Choisissez un modèle si vous en utilisez un.
6. Ajoutez les lignes avec compte, libellé, débit et crédit.
7. Contrôlez les totaux avant l'enregistrement.
8. Enregistrez le brouillon, ou utilisez la validation proposée si votre parcours et vos droits la permettent.

![Écriture manuelle : en-tête et lignes comptables](img/fr/k-entry.png)

**Résultat :** l'écriture apparaît dans la liste avec son numéro et son statut.

**Astuce :** dans un exemple à deux lignes de 10 000 XAF, le total débit doit être 10 000 et le total crédit 10 000. Choisissez les comptes de votre pièce réelle selon votre procédure ; le logiciel ne décide pas à votre place de la nature de l'opération.

## Valider une écriture

1. Retrouvez l'écriture en brouillon.
2. Contrôlez date, journal, agence, libellé et justificatif.
3. Contrôlez chaque compte et montant.
4. Vérifiez l'égalité débit/crédit.
5. Utilisez **Valider** et confirmez.
6. Vérifiez le statut **Validée**.

**Résultat :** l'écriture est retenue par les états fondés sur les écritures validées, sous réserve de leur période et de leurs filtres.

**En cas de problème :** un équilibre correct ne suffit pas si un compte est fermé, non imputable ou incompatible avec le journal. Lisez le motif exact.

## Corriger une écriture

Pour un brouillon modifiable, ouvrez **Modifier**, corrigez la pièce puis contrôlez à nouveau ses totaux.

Pour une écriture validée, utilisez le parcours d'invalidation ou de contre-passation autorisé. Indiquez le motif et la date demandés, puis vérifiez l'écriture initiale et sa correction. Les écritures issues d'un lot possèdent aussi des règles de traitement au niveau de la transaction.

**Attention :** ne ressaisissez pas une écriture complète avant de vérifier si elle existe déjà. Ne supprimez pas une opération source pour faire disparaître un doublon comptable.

# Importer les modules métier

## Préparer les sources

**Objectif :** importer des données déjà contrôlées dans leur module, sur un périmètre explicite.

Avant l'import, vérifiez avec les responsables : ventes et règlements commerciaux, encaissements transport, bulletins approuvés, paiements validés et mouvements à reprendre. Vérifiez les comptes portés par les trésoreries, rubriques et types d'opérations, ainsi que les correspondances utilisées par l'import.

| Module source | Exemples de types proposés |
|---|---|
| Transvia | Réservations/billetterie, colisage, dépenses. |
| Talencia · RH & Paie | Salaires, paiements. |
| Mercantis | Achats, ventes, variations de stock, règlements clients/fournisseurs, opérations diverses. |

**Résultat :** le comptable sait ce qu'il reprend et ce qui reste à traiter séparément.

## Prévisualiser puis importer un lot

1. Ouvrez **Saisies comptables › Transactions**.
2. Cliquez sur **Importer**.
3. Choisissez le **Module** et le **Type d'importation**.
4. Choisissez l'agence ou le périmètre global autorisé.
5. Vérifiez le **Journal** proposé.
6. Choisissez **Mois** ou **Dates**, puis la période.
7. Cliquez sur **Aperçu**.
8. Examinez les écritures annoncées et les avertissements.
9. Utilisez **Modifier la source** si le périmètre est incorrect.
10. Cliquez sur **Importer … écriture(s)** lorsque l'aperçu est approuvé.
11. Contrôlez le lot créé dans **Transactions**.

![Assistant d'import : source, journal et période](img/fr/k-import.png)

**Résultat :** un lot regroupe les écritures importées. Son état dépend de la validation automatique ou manuelle configurée.

**En cas de problème :** un import du même type, module, agence et période peut être refusé comme déjà réalisé. Consultez le lot existant avant de tenter un nouveau périmètre.

## Valider un lot et traiter une validation partielle

1. Ouvrez le détail du lot et ses opérations.
2. Examinez les comptes, les montants et les dates.
3. Utilisez **Valider** sur la transaction autorisée.
4. Vérifiez le statut final et le rapport de validation.
5. Si le lot est **Partiel**, relevez les écritures rejetées et leur motif.
6. Faites corriger la correspondance ou la donnée concernée selon la procédure approuvée.
7. Recontrôlez les écritures restantes avant reprise de leur validation.

![Transactions : un lot partiel doit être examiné](img/fr/k-batches.png)

**Résultat :** **Validée** signifie que les écritures du lot ont été validées ; **Partielle** signifie qu'il en reste à traiter.

**En cas de problème :** dans Amour Mezam, un paiement d'impôts importé au journal PAIE comportait un compte ne satisfaisant pas sa règle. L'écriture est restée en brouillon bien que son débit égale son crédit. Vérifiez journal et imputation ; ne déclenchez pas un deuxième paiement de salaire ou de taxe pour corriger un import comptable.

## Choisir les dates à comparer

Un import mensuel peut créer des écritures datées en fin de mois. Un rapport arrêté au 20 décembre ne reprend pas une écriture du 31 décembre, même si l'import a été effectué pendant la même séance.

1. Vérifiez les dates des écritures du lot.
2. Choisissez une période de rapport qui correspond au contrôle voulu.
3. Distinguez la semaine observée du mois comptable complet.
4. Comparez les mêmes agences, journaux et statuts.

**Résultat :** une différence de période est identifiée avant d'être prise pour une écriture manquante.

# Consulter et exporter les états

## Produire une balance

1. Ouvrez **États financiers › Balance**.
2. Choisissez les dates **Du** et **Au**.
3. Vérifiez l'exercice, l'agence et le mode de présentation.
4. Retirez les filtres de classe ou de préfixe si vous souhaitez une vue globale.
5. Lancez l'état.
6. Comparez ouverture, mouvements et soldes.
7. Utilisez l'export CSV ou l'impression proposés.

![Balance : période et mouvements à contrôler](img/fr/k-balance.png)

**Résultat :** les comptes affichent les montants correspondant au périmètre choisi.

**Attention :** un état limité à une classe ou à certains comptes n'a pas nécessairement un total débit égal au crédit. Les brouillons ne font pas partie des écritures validées ; les soldes d'ouverture doivent avoir été préparés pour un contrôle de comptabilité complète.

## Lire le relevé, le journal et le grand livre

| État | Choix à vérifier | Question principale |
|---|---|---|
| Relevé de compte | Compte et période | Quels mouvements expliquent ce solde ? |
| Journal | Journal et période | Quelles écritures ont été enregistrées ici ? |
| Grand livre | Période, classe/préfixe et agence | Quels mouvements composent les comptes ? |

1. Ouvrez l'état voulu.
2. Renseignez les paramètres obligatoires.
3. Lancez le calcul.
4. Retrouvez les références des pièces dans les lignes.
5. Vérifiez les filtres avant d'exporter ou imprimer.

## Produire le bilan et le compte de résultat

1. Vérifiez que l'exercice et la date d'arrêté sont corrects.
2. Contrôlez les écritures en attente et les lots partiels.
3. Ouvrez **Bilan** ou **Compte de résultat**.
4. Lancez l'état avec les paramètres voulus.
5. Faites examiner le document par le responsable comptable avant diffusion.

**Résultat :** le logiciel présente les données comptables enregistrées selon la structure de ses états. L'édition d'un état ne constitue pas, à elle seule, une certification des comptes ni une déclaration réglementaire.

# Clôture et organisation du travail

## Préparer la clôture d'un exercice

**Avant de commencer :** cette opération relève du responsable habilité. Préparez une sauvegarde et assurez-vous que les traitements métier et comptables ont été vérifiés.

1. Contrôlez les écritures en brouillon et les lots partiels.
2. Rapprochez les comptes avec les pièces et modules d'origine.
3. Vérifiez les soldes d'ouverture et les opérations de fin d'exercice.
4. Ouvrez l'exercice dans **Exercices** et examinez le contrôle de clôture proposé.
5. Faites examiner les blocages, reports et écritures annoncés.
6. Confirmez la clôture seulement après décision du responsable.
7. Vérifiez le nouvel état de l'exercice et les reports produits.

**Attention :** une clôture peut créer des écritures et modifier les possibilités de saisie. Une réouverture est un traitement encadré, pas une façon ordinaire de corriger une pièce.

## Faire le contrôle quotidien du comptable

Chaque jour, recherchez les nouveaux lots, les écritures non validées et les rejets. Comparez les dates et références avec les modules d'origine. Après correction d'un problème, vérifiez son résultat métier et son résultat comptable séparément. Conservez la période, le journal, le numéro de transaction et le motif exact lorsque vous transmettez une anomalie.

Pour une erreur technique après validation, recherchez d'abord l'écriture et son lot avant de relancer. Le contrôle Amour Mezam a montré des verrouillages lors d'écritures SQLite simultanées ; un message d'erreur ne permet pas de conclure seul si une autre opération liée a réussi.
