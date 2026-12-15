---
titre: Equilibra · Tenir et contrôler les comptes
sous-titre: Guide des tâches
accroche: Vos travaux quotidiens, de fin de période et occasionnels, étape par étape.
roles: Utilisateurs et responsables habilités
version: 2.0
date: 15 décembre 2026
task_pages: true
---

# Choisir votre travail

Choisissez d'abord votre travail dans le sommaire. Chaque fiche indique les prérequis, les actions à effectuer et le résultat à contrôler. Les exemples utilisent Amour Mezam et des montants en XAF. Adaptez les dates à votre période réelle. Les tâches de préparation sont en fin de guide : utilisez-les lorsqu'une référence manque.

# Au quotidien

## EQU-01 — Saisir une écriture manuelle équilibrée

**Pour :** Comptable

**Objectif :** Enregistrer une pièce justifiée en brouillon pour contrôle. Exemple pédagogique : deux lignes de 10000 XAF.

**Avant de commencer :** L’exercice et le journal sont ouverts. Les comptes existent et sont imputables. Vous pouvez créer des opérations. Le responsable a déterminé l’imputation réelle.

1. Ouvrez **Saisies comptables › Opérations**.
2. Cliquez sur **Nouvelle écriture**.
3. Choisissez **Agence** et **Journal**.
4. Laissez **Modèle : Aucun modèle** pour cette saisie libre.
5. Saisissez la **Date** réelle de la pièce.
6. Saisissez **Libellé** ; exemple : Achat fournitures pièce FC-15.
7. Dans la première ligne, saisissez le **Compte** débité et choisissez le compte final proposé.
8. Saisissez son **Libellé** puis **Débit : 10000**, en laissant Crédit vide.
9. Sur une deuxième ligne, choisissez le compte crédité ; utilisez **Ajouter une ligne** si nécessaire.
10. Saisissez **Crédit : 10000**, en laissant Débit vide.
11. Vérifiez les totaux et **Écriture équilibrée**.
12. Cliquez sur **Enregistrer le brouillon**.
13. Notez le numéro de l’écriture pour joindre sa pièce et la valider avec [EQU-02](#equ-02-joindre-la-pice-et-valider-une-criture).


**Résultat :** L’écriture apparaît en Brouillon. Un brouillon n’est pas encore retenu par les états des écritures validées.

**En cas de problème :** Montant négatif : saisissez un montant positif dans la colonne débit/crédit correcte. Compte refusé : contrôlez l’état du compte et les préfixes autorisés du journal. Le bouton Équilibrer ne décide pas de l’imputation correcte.

## EQU-02 — Joindre la pièce et valider une écriture

**Pour :** Comptable

**Objectif :** Faire entrer une écriture contrôlée dans les états comptables.

**Avant de commencer :** Le brouillon [EQU-01](#equ-01-saisir-une-criture-manuelle-quilibre) existe. Vous pouvez joindre une pièce et valider. Les documents exigés par le modèle sont disponibles.

1. Dans **Saisies comptables › Opérations**, recherchez le numéro.
2. Ouvrez le **Détail**.
3. Contrôlez agence, date, journal, comptes et égalité débit/crédit.
4. Lisez **Avant de valider** pour les pièces ou données manquantes.
5. Cliquez sur **Envoyer une pièce jointe**.
6. Choisissez le PDF, JPG ou PNG de la pièce ; attendez son apparition dans **Pièces jointes**.
7. Cliquez sur **Valider**.
8. Confirmez si la boîte de confirmation le demande.
9. Vérifiez le statut **Validée**, puis sa présence dans le journal de la période.


**Résultat :** L’écriture validée est retenue par les états qui incluent sa date, son agence et son journal.

**En cas de problème :** Valider désactivé : lisez Avant de valider. Une écriture équilibrée peut rester refusée pour justificatif, compte fermé, compte non imputable ou règle de journal. Corrigez la cause ; ne retirez pas une règle pour forcer la validation.

## EQU-03 — Corriger une écriture en brouillon

**Pour :** Comptable

**Objectif :** Rectifier la pièce existante sans en créer une seconde.

**Avant de commencer :** L’écriture est Brouillon et sa période reste ouverte. Vous pouvez la modifier.

1. Recherchez l’écriture dans **Saisies comptables › Opérations**.
2. Ouvrez **Modifier** sur sa ligne.
3. Corrigez le champ ou la ligne identifié dans le justificatif.
4. Utilisez **Ajouter une ligne** pour une ligne manquante, ou **Supprimer la ligne** pour une ligne erronée autorisée.
5. Vérifiez l’égalité des totaux.
6. Cliquez sur **Enregistrer le brouillon**.
7. Rouvrez la pièce et contrôlez la correction avant [EQU-02](#equ-02-joindre-la-pice-et-valider-une-criture).


**Résultat :** Le même numéro conserve les données corrigées et son historique.

**En cas de problème :** Une écriture validée ou système peut ne pas être modifiable. Utilisez l’invalidation ou la contre-passation autorisée, jamais la suppression du document source pour faire disparaître l’erreur.

## EQU-V01 — Consulter : Imprimer — Opérations

**Pour :** Comptable habilité

**Objectif :** Retrouver le document ou l'historique lié à la bonne fiche, sans ressaisir ses données.

**Avant de commencer :** Vous pouvez consulter la fiche dans son agence et ouvrir ce document. Préparez sa référence exacte.

1. Ouvrez **Saisies comptables › Opérations**.
2. Recherchez le nom ou le numéro de la fiche concernée.
3. Sur sa ligne, ouvrez le menu **•••**.
4. Cliquez sur **Imprimer**.
5. Contrôlez la référence, le nom et les dates du document avant d'utiliser ses chiffres.
6. Cliquez sur **Imprimer** dans le document si vous devez le remettre sur papier ou en PDF.
7. Vérifiez le document produit et classez-le avec la référence d'origine.


**Résultat :** Le document ouvert correspond à la fiche choisie. Une consultation ou une impression ne modifie pas son état ni son règlement.

**En cas de problème :** Si le document est vide, vérifiez la référence et les dates. Si le bouton manque, vérifiez le droit et l'état de la fiche. Pour un problème d'impression, contrôlez le PDF ou la file d'attente avant de recommencer.

# Fin de journée ou de période

## EQU-05 — Importer les opérations d’un module métier

**Pour :** Comptable

**Objectif :** Reprendre les données déjà contrôlées sans recréer leurs paiements.

**Avant de commencer :** Le module source est installé. Les sources, comptes de trésorerie/rubriques et journal d’import ont été vérifiés. Vous pouvez importer les transactions.

1. Ouvrez **Saisies comptables › Transactions**.
2. Cliquez sur **Importer**.
3. Choisissez **Module** : Transvia, Talencia ou Mercantis ; attendez le rechargement des types.
4. Choisissez **Type d’importation** correspondant aux données contrôlées, par exemple les paiements pour la paie réglée.
5. Choisissez **Agence** et **Journal**.
6. Choisissez **Mois** puis mois et année, ou **Dates** puis début et fin.
7. Cliquez sur **Aperçu**.
8. Contrôlez nombre, dates, comptes, montants et avertissements de chaque écriture.
9. Si le périmètre est erroné, cliquez sur **Modifier la source** et reprenez les choix.
10. Cliquez sur **Importer … écriture(s)** lorsque l’aperçu est approuvé.
11. Dans Transactions, ouvrez le lot créé et contrôlez son état.


**Résultat :** Un lot regroupe les écritures générées. Selon le paramétrage, elles sont brouillons ou validées ; l’argent n’est pas payé une seconde fois.

**En cas de problème :** Import déjà réalisé : consultez le lot existant. Un mois peut produire des écritures au dernier jour du mois ; un état arrêté avant cette date ne les montre pas. Ne multipliez pas les imports pour compenser une différence de filtre.

## EQU-06 — Valider un lot et retrouver les écritures rejetées

**Pour :** Comptable

**Objectif :** Contrôler l’import jusqu’à sa validation complète ou identifier précisément les rejets.

**Avant de commencer :** Le lot [EQU-05](#equ-05-importer-les-oprations-dun-module-mtier) existe. Vous pouvez consulter ses opérations et valider des transactions.

1. Ouvrez **Saisies comptables › Transactions** et recherchez le numéro du lot.
2. Ouvrez **Actions › Voir les opérations**.
3. Contrôlez dates, journaux, comptes et montants des opérations.
4. Revenez au lot et cliquez sur **Valider**.
5. Lisez le résultat ; si le lot est Partiel, relevez les numéros et motifs de rejet.
6. Ouvrez chaque opération rejetée et corrigez l’imputation autorisée ou la pièce manquante.
7. Revenez au lot pour reprendre la validation des écritures encore en attente.
8. Vérifiez le statut final et l’absence d’écriture rejetée non traitée.


**Résultat :** Les écritures acceptées sont Validées. Un lot Partiel reste un travail à traiter, même si certaines lignes sont équilibrées.

**En cas de problème :** Exemple Amour Mezam : le journal PAIE refusait un compte ne respectant pas ses préfixes. Faites corriger l’imputation ; n’effectuez pas un deuxième paiement de salaire ou d’impôt pour corriger le lot.

## EQU-REPORT-balance — Produire une balance

**Pour :** Comptable

**Objectif :** Éditer l’état correspondant à la même période, aux mêmes comptes et au même périmètre que votre contrôle.

**Avant de commencer :** Les écritures à inclure sont Validées. Les soldes d’ouverture sont préparés et vous pouvez consulter les états ; l’export exige le droit correspondant.

1. Ouvrez **États comptables › Balance**.
2. Choisissez **Exercice** ; le choix remplit les dates de cet exercice.
3. Choisissez **Mode d’affichage** et **Type de compte** ; laissez Tous les comptes pour une vue globale.
4. Choisissez **Agence** ou Toutes les agences autorisées.
5. Saisissez **Date début** et **Date fin** ; exemple : 01/12/2026 au 31/12/2026.
6. Cliquez sur **Générer**.
7. Vérifiez le titre et la période dans le document obtenu.
8. Utilisez **Exporter (CSV)** ou **Imprimer** après contrôle.


**Résultat :** L’état est calculé sur les écritures validées retenues par ses filtres. Conservez la période et les paramètres avec l’export.

**En cas de problème :** Montant manquant : comparez statut, date de pièce, agence, journal et filtres de compte. Une balance filtrée sur une classe n’est pas forcément équilibrée globalement. Bilan et résultat exigent un contrôle comptable avant diffusion.

## EQU-REPORT-releve — Expliquer le solde d’un compte

**Pour :** Comptable

**Objectif :** Éditer l’état correspondant à la même période, aux mêmes comptes et au même périmètre que votre contrôle.

**Avant de commencer :** Les écritures à inclure sont Validées. Les soldes d’ouverture sont préparés et vous pouvez consulter les états ; l’export exige le droit correspondant.

1. Ouvrez **États comptables › Relevé de compte**.
2. Choisissez **Exercice** ; le choix remplit les dates de cet exercice.
3. Dans **Compte**, saisissez le numéro exact et choisissez sa proposition.
4. Choisissez **Agence** ou Toutes les agences autorisées.
5. Saisissez **Date début** et **Date fin** ; exemple : 01/12/2026 au 31/12/2026.
6. Cliquez sur **Générer**.
7. Vérifiez le titre et la période dans le document obtenu.
8. Utilisez **Exporter (CSV)** ou **Imprimer** après contrôle.


**Résultat :** L’état est calculé sur les écritures validées retenues par ses filtres. Conservez la période et les paramètres avec l’export.

**En cas de problème :** Montant manquant : comparez statut, date de pièce, agence, journal et filtres de compte. Une balance filtrée sur une classe n’est pas forcément équilibrée globalement. Bilan et résultat exigent un contrôle comptable avant diffusion.

## EQU-REPORT-journal — Contrôler les écritures d’un journal

**Pour :** Comptable

**Objectif :** Éditer l’état correspondant à la même période, aux mêmes comptes et au même périmètre que votre contrôle.

**Avant de commencer :** Les écritures à inclure sont Validées. Les soldes d’ouverture sont préparés et vous pouvez consulter les états ; l’export exige le droit correspondant.

1. Ouvrez **États comptables › Journal**.
2. Choisissez **Exercice** ; le choix remplit les dates de cet exercice.
3. Choisissez **Journal**, ou Tous les journaux pour le journal général.
4. Choisissez **Agence** ou Toutes les agences autorisées.
5. Saisissez **Date début** et **Date fin** ; exemple : 01/12/2026 au 31/12/2026.
6. Cliquez sur **Générer**.
7. Vérifiez le titre et la période dans le document obtenu.
8. Utilisez **Exporter (CSV)** ou **Imprimer** après contrôle.


**Résultat :** L’état est calculé sur les écritures validées retenues par ses filtres. Conservez la période et les paramètres avec l’export.

**En cas de problème :** Montant manquant : comparez statut, date de pièce, agence, journal et filtres de compte. Une balance filtrée sur une classe n’est pas forcément équilibrée globalement. Bilan et résultat exigent un contrôle comptable avant diffusion.

## EQU-REPORT-grandlivre — Consulter les mouvements du grand livre

**Pour :** Comptable

**Objectif :** Éditer l’état correspondant à la même période, aux mêmes comptes et au même périmètre que votre contrôle.

**Avant de commencer :** Les écritures à inclure sont Validées. Les soldes d’ouverture sont préparés et vous pouvez consulter les états ; l’export exige le droit correspondant.

1. Ouvrez **États comptables › Grand livre**.
2. Choisissez **Exercice** ; le choix remplit les dates de cet exercice.
3. Choisissez **Type de compte** et renseignez **Comptes commençant par** seulement si vous voulez limiter les comptes.
4. Choisissez **Agence** ou Toutes les agences autorisées.
5. Saisissez **Date début** et **Date fin** ; exemple : 01/12/2026 au 31/12/2026.
6. Cliquez sur **Générer**.
7. Vérifiez le titre et la période dans le document obtenu.
8. Utilisez **Exporter (CSV)** ou **Imprimer** après contrôle.


**Résultat :** L’état est calculé sur les écritures validées retenues par ses filtres. Conservez la période et les paramètres avec l’export.

**En cas de problème :** Montant manquant : comparez statut, date de pièce, agence, journal et filtres de compte. Une balance filtrée sur une classe n’est pas forcément équilibrée globalement. Bilan et résultat exigent un contrôle comptable avant diffusion.

## EQU-REPORT-bilan — Produire le bilan à une date donnée

**Pour :** Comptable

**Objectif :** Éditer l’état correspondant à la même période, aux mêmes comptes et au même périmètre que votre contrôle.

**Avant de commencer :** Les écritures à inclure sont Validées. Les soldes d’ouverture sont préparés et vous pouvez consulter les états ; l’export exige le droit correspondant.

1. Ouvrez **États comptables › Bilan**.
2. Choisissez **Exercice** ; le choix remplit les dates de cet exercice.
3. Choisissez **Agence** ou Toutes les agences autorisées.
4. Saisissez **Date de référence** de l’arrêté ; exemple : 31/12/2026.
5. Cliquez sur **Générer**.
6. Vérifiez le titre et la période dans le document obtenu.
7. Utilisez **Exporter (CSV)** ou **Imprimer** après contrôle.


**Résultat :** L’état est calculé sur les écritures validées retenues par ses filtres. Conservez la période et les paramètres avec l’export.

**En cas de problème :** Montant manquant : comparez statut, date de pièce, agence, journal et filtres de compte. Une balance filtrée sur une classe n’est pas forcément équilibrée globalement. Bilan et résultat exigent un contrôle comptable avant diffusion.

## EQU-REPORT-resultat — Produire le compte de résultat

**Pour :** Comptable

**Objectif :** Éditer l’état correspondant à la même période, aux mêmes comptes et au même périmètre que votre contrôle.

**Avant de commencer :** Les écritures à inclure sont Validées. Les soldes d’ouverture sont préparés et vous pouvez consulter les états ; l’export exige le droit correspondant.

1. Ouvrez **États comptables › Compte de résultat**.
2. Choisissez **Exercice** ; le choix remplit les dates de cet exercice.
3. Choisissez **Agence** ou Toutes les agences autorisées.
4. Saisissez **Date de référence** de l’arrêté ; exemple : 31/12/2026.
5. Cliquez sur **Générer**.
6. Vérifiez le titre et la période dans le document obtenu.
7. Utilisez **Exporter (CSV)** ou **Imprimer** après contrôle.


**Résultat :** L’état est calculé sur les écritures validées retenues par ses filtres. Conservez la période et les paramètres avec l’export.

**En cas de problème :** Montant manquant : comparez statut, date de pièce, agence, journal et filtres de compte. Une balance filtrée sur une classe n’est pas forcément équilibrée globalement. Bilan et résultat exigent un contrôle comptable avant diffusion.

# Quand la situation se présente

## EQU-04 — Contre-passer une écriture validée

**Pour :** Responsable comptable

**Objectif :** Créer une écriture inverse traçable avant la correction approuvée.

**Avant de commencer :** L’écriture est Validée, n’est pas une écriture système et peut être contre-passée. Vous disposez du droit spécifique ; date et journal courants peuvent recevoir l’inverse.

1. Ouvrez le **Détail** de l’écriture à corriger.
2. Contrôlez son numéro, sa date et ses montants.
3. Cliquez sur **Contre-passer**.
4. Lisez la confirmation : l’inverse sera créé en brouillon à la date du jour et dans le même journal.
5. Confirmez avec **Contre-passer**.
6. Retrouvez la nouvelle écriture et vérifiez sa référence à l’origine.
7. Contrôlez comptes et montants inversés, puis validez-la avec [EQU-02](#equ-02-joindre-la-pice-et-valider-une-criture) si elle est approuvée.


**Résultat :** Un brouillon inverse lié à l’écriture initiale existe. Sa création seule ne l’intègre pas aux états validés.

**En cas de problème :** Action absente : vérifiez statut, écriture système et droit. Si la date du jour est hors période ouverte, faites traiter la date de correction par le responsable avant toute nouvelle saisie.

## EQU-CLOSE — Clôturer un exercice après contrôle

**Pour :** Responsable comptable

**Objectif :** Exécuter la clôture autorisée avec ses écritures de report.

**Avant de commencer :** Les écritures, imports et soldes sont contrôlés. Les comptes et journaux de clôture/ouverture sont configurés. Une sauvegarde vérifiée existe. Vous pouvez clôturer l’exercice.

1. Ouvrez **Configurations › Exercices**.
2. Sur l’exercice concerné, ouvrez **Actions › Clôturer l’exercice**.
3. Lisez les blocages et le programme d’écritures proposé.
4. Si un point bloque, cliquez sur **Annuler**, corrigez la cause puis rouvrez le contrôle.
5. Si la clôture est anticipée et approuvée, cochez la confirmation explicite de clôture anticipée.
6. Cliquez sur **Clôturer l’exercice** une seule fois.
7. Vérifiez l’ancien exercice Clôturé et l’exercice suivant.
8. Contrôlez les écritures de résultat et d’à-nouveaux annoncées dans l’aperçu.


**Résultat :** L’exercice est clôturé et les reports prévus sont créés. L’affectation ultérieure du résultat reste un travail comptable distinct.

**En cas de problème :** Après une erreur technique, recherchez d’abord les écritures système et le statut des deux exercices avant de relancer. Ne modifiez pas manuellement une écriture système de clôture.

## EQU-SUBACCOUNT — Créer un sous-compte dans une branche du plan

**Pour :** Comptable habilité

**Objectif :** Ajouter un compte détaillé approuvé sans modifier les numéros existants.

**Avant de commencer :** Le compte parent et le numéro de sous-compte sont approuvés. Vous pouvez créer les comptes.

1. Ouvrez **Configurations › Plan comptable** et recherchez le parent.
2. Ouvrez **Actions › Créer un sous-compte**.
3. Vérifiez **Numéro de compte** et saisissez le numéro final approuvé.
4. Saisissez **Intitulé** et l’**Agence** si le compte est limité.
5. Renseignez **Solde initial (+ débit, − crédit)** uniquement d’après une balance d’ouverture approuvée ; sinon laissez zéro.
6. Laissez la création d’une série désactivée pour ce compte unique.
7. Cliquez sur **Créer**, puis vérifiez le compte et sa possibilité d’imputation.


**Résultat :** Le sous-compte existe sous le numéro choisi. Un compte initial n’est pas une écriture d’ouverture supplémentaire.

**En cas de problème :** Numéro existant : retrouvez le compte avant de recommencer. Un compte non final peut ne pas être imputable selon le paramétrage.

## EQU-TEMPLATE-LINES — Définir les lignes d’une écriture type

**Pour :** Responsable comptable

**Objectif :** Préparer les comptes et flux proposés à la saisie récurrente.

**Avant de commencer :** Le modèle existe. Le schéma d’écriture est approuvé et vous pouvez modifier ses lignes.

1. Ouvrez **Configurations › Modèles de saisie** et retrouvez le modèle.
2. Cliquez sur **Lignes du modèle (flux)**.
3. Choisissez **Type de flux** et **Obligatoire** pour la première ligne.
4. Saisissez **Comptes autorisés** avec les numéros/préfixes approuvés séparés par des virgules.
5. Saisissez **Libellé**, **Montant** par défaut si prévu, et **Commentaire** utile.
6. Cliquez sur **Ajouter une ligne** pour compléter le schéma débit/crédit.
7. Réservez le type Équilibre à la ligne qui doit recevoir la différence prévue par le modèle.
8. Cliquez sur **Enregistrer**.


**Résultat :** Les lignes enregistrées sont proposées à la prochaine saisie avec ce modèle ; un modèle contrôlé peut empêcher d’ajouter/supprimer des lignes.

**En cas de problème :** Ne saisissez pas un préfixe trop large pour contourner une imputation. Contrôlez le modèle sur un brouillon avant de l’utiliser en série.

## EQU-TEMPLATE-USE — Saisir une pièce à partir d’un modèle

**Pour :** Comptable

**Objectif :** Reprendre les lignes approuvées au lieu de reconstruire l’écriture.

**Avant de commencer :** Le modèle est actif, ses lignes sont configurées et les comptes sont ouverts.

1. Dans **Configurations › Modèles de saisie**, retrouvez le modèle.
2. Cliquez sur **Saisir avec ce modèle**.
3. Vérifiez le **Modèle** choisi dans l’éditeur.
4. Choisissez **Agence**, **Journal**, **Date** et saisissez **Libellé**.
5. Vérifiez les comptes proposés et renseignez les montants de votre justificatif sur les lignes autorisées.
6. Contrôlez l’équilibre et les pièces attendues.
7. Cliquez sur **Enregistrer le brouillon**.
8. Suivez [EQU-02](#equ-02-joindre-la-pice-et-valider-une-criture) pour joindre la pièce et valider.


**Résultat :** Un brouillon conserve la référence au modèle et les données propres à la pièce.

**En cas de problème :** Lignes impossibles à modifier : le modèle peut imposer une édition contrôlée. Demandez un modèle adapté au lieu d’élargir des droits ou de changer une règle comptable.

## EQU-A01 — Rouvrir : Exercices

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Rouvrir » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Clôturé.

1. Ouvrez **Configurations › Exercices**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Rouvrir**.
6. Dans **Motif de la réouverture**, saisissez l'information exacte demandée, en décrivant les faits et leur référence vérifiable.
7. Lisez la confirmation, puis confirmez avec **Rouvrir**.
8. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A02 — Annuler l'exercice : Exercices

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Annuler l'exercice » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : En cours.

1. Ouvrez **Configurations › Exercices**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Annuler l'exercice**.
6. Dans **Motif**, saisissez l'information exacte demandée, en décrivant les faits et leur référence vérifiable.
7. Lisez la confirmation, puis confirmez avec **Annuler l'exercice**.
8. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A03 — Définir comme exercice courant : Exercices

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Définir comme exercice courant » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action.

1. Ouvrez **Configurations › Exercices**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Définir comme exercice courant**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A04 — Fermer le compte : Plan comptable

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Fermer le compte » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Ouvert. Effet annoncé : Plus aucune écriture ne pourra être imputée sur ce compte ni sur ses sous-comptes.

1. Ouvrez **Configurations › Plan comptable**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Fermer le compte**.
6. Lisez la confirmation, puis confirmez avec **Fermer le compte**.
7. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A05 — Ouvrir le compte : Plan comptable

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Ouvrir le compte » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Fermé.

1. Ouvrez **Configurations › Plan comptable**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Ouvrir le compte**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A06 — Fermer : Journaux comptables

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Fermer » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Ouvert. Effet annoncé : Plus aucune écriture ne pourra être saisie dans ce journal.

1. Ouvrez **Configurations › Journaux comptables**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Fermer**.
6. Lisez la confirmation, puis confirmez avec **Fermer**.
7. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A07 — Ouvrir : Journaux comptables

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Ouvrir » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Fermé.

1. Ouvrez **Configurations › Journaux comptables**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Ouvrir**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A08 — Désactiver : Modèles de saisie

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Désactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Actif.

1. Ouvrez **Configurations › Modèles de saisie**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Désactiver**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A09 — Activer : Modèles de saisie

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Activer » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Inactif.

1. Ouvrez **Configurations › Modèles de saisie**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Activer**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A10 — Invalider : Opérations

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Invalider » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Validée.

1. Ouvrez **Saisies comptables › Opérations**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Invalider**.
6. Dans **Motif de l'invalidation**, saisissez l'information exacte demandée, en décrivant les faits et leur référence vérifiable.
7. Lisez la confirmation, puis confirmez avec **Invalider**.
8. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## EQU-A11 — Invalider : Transactions

**Pour :** Comptable habilité

**Objectif :** Appliquer la décision « Invalider » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Validée, Partielle.

1. Ouvrez **Saisies comptables › Transactions**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Invalider**.
6. Dans **Motif**, saisissez l'information exacte demandée, en décrivant les faits et leur référence vérifiable.
7. Lisez la confirmation, puis confirmez avec **Invalider**.
8. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

# Préparer les données nécessaires

## EQU-S01 — Régler : Exercice courant

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. L'exercice courant détermine la période par défaut des saisies et des états.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configurations › Paramétrage** dans le module.
2. Cliquez sur la section **Exercice courant**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Exercice courant** * | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Devise de tenue** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## EQU-S02 — Régler : Numérotation

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. %n = numéro séquentiel complété à la taille, %Y = année sur 4 chiffres, %y %m %d %H %M %S = date et heure. Exemple : 00377/2026. Le dernier numéro porte sur l'exercice courant.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configurations › Paramétrage** dans le module.
2. Cliquez sur la section **Numérotation**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Format n° opération** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Taille n° opération** * | Saisissez le nombre approuvé. Minimum : 0. |
| **Dernier n° opération** | Saisissez le nombre approuvé. Minimum : 0. |
| **Format n° transaction** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Taille n° transaction** * | Saisissez le nombre approuvé. Minimum : 0. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## EQU-S03 — Régler : Règles de saisie

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. L'équilibre débit = crédit est garanti par la base de données : il ne peut pas être désactivé.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configurations › Paramétrage** dans le module.
2. Cliquez sur la section **Règles de saisie**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Imputer uniquement des comptes finaux** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |
| **Équilibre débit = crédit obligatoire pour valider** | Valeur imposée par le système ; ne peut pas être modifiée ici. |
| **Autoriser une date hors exercice ouvert** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |
| **Autoriser la modification d'une écriture validée** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |
| **Valider automatiquement les écritures importées** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |
| **Pièce jointe obligatoire pour valider** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## EQU-S04 — Régler : Clôture

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. Comptes et journaux utilisés par la clôture de l'exercice et les à-nouveaux.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configurations › Paramétrage** dans le module.
2. Cliquez sur la section **Clôture**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Résultat : bénéfice** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Résultat : perte** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Report à nouveau créditeur** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Report à nouveau débiteur** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Journal des à-nouveaux** * | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Journal de clôture** * | Sélectionnez l'élément existant correspondant à votre pièce. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## EQU-S05 — Régler : Alertes

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. 

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configurations › Paramétrage** dans le module.
2. Cliquez sur la section **Alertes**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Seuil d'alerte de trésorerie (XAF)** * | Saisissez le nombre approuvé. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## EQU-R01 — Ajouter : Exercices

**Pour :** Comptable habilité

**Objectif :** Enregistrer une nouvelle fiche de Exercices utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Exercices. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configurations › Exercices**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouvel exercice**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Année** * | Saisissez le nombre approuvé. Minimum : 0. |
| **Date de début** * | Utilisez le calendrier pour la date du justificatif ; exemple : 15/12/2026. |
| **Date de fin** * | Utilisez le calendrier pour la date du justificatif ; exemple : 15/12/2026. |
| **Régime d'imposition** * | Choisissez : Réel, Simplifié. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## EQU-R02 — Ajouter : Plan comptable

**Pour :** Comptable habilité

**Objectif :** Enregistrer une nouvelle fiche de Plan comptable utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Plan comptable. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configurations › Plan comptable**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau compte**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Numéro de compte** * | Utilisez un code unique conforme à votre numérotation ; recherchez d'abord un doublon. Chiffres uniquement ; le compte parent doit exister. |
| **Intitulé** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Agence** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Solde initial (+ débit, − crédit)** * | Saisissez le nombre approuvé (XAF). Valeur proposée : 0. Reprise de soldes uniquement (premier exercice). |
| **Description** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Créer une série de sous-comptes** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |
| **Nombre à créer** | Saisissez le nombre approuvé. Minimum : 1. Visible lorsque Créer une série de sous-comptes = on. |
| **Numéro de début** | Saisissez le nombre approuvé. Valeur proposée : 1. Minimum : 0. Ex. 4011 + 001 → 4011001, 4011002… Visible lorsque Créer une série de sous-comptes = on. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## EQU-R03 — Ajouter : Journaux comptables

**Pour :** Comptable habilité

**Objectif :** Enregistrer une nouvelle fiche de Journaux comptables utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Journaux comptables. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configurations › Journaux comptables**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau journal**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Code** * | Utilisez un code unique conforme à votre numérotation ; recherchez d'abord un doublon. |
| **Libellé** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Agence** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Imputation** * | Choisissez : Manuel, Automatique. Automatique : alimenté par les imports des autres modules. |
| **Comptes de contrepartie** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Préfixes séparés par des virgules (ex. 5211). Vide = tous. |
| **Format n° de pièce** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Taille** * | Saisissez le nombre approuvé. Valeur proposée : 4. Minimum : 0. |
| **Gestionnaires** | Sélectionnez l'élément existant correspondant à votre pièce ; plusieurs choix sont possibles. Aucun gestionnaire : journal ouvert à tous les comptables. |
| **Dernier numéro** | Saisissez le nombre approuvé. Minimum : 0. Exercice courant : prochain n° de pièce = dernier + 1. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## EQU-R04 — Ajouter : Modèles de saisie

**Pour :** Comptable habilité

**Objectif :** Enregistrer une nouvelle fiche de Modèles de saisie utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Modèles de saisie. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configurations › Modèles de saisie**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau modèle**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Agence** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Code** * | Utilisez un code unique conforme à votre numérotation ; recherchez d'abord un doublon. |
| **Type d'édition** * | Choisissez : Édition libre, Édition contrôlée. |
| **Groupe** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Libellé** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Journal par défaut** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Pièces justificatives attendues (une par ligne)** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Renseigné : une pièce jointe est exigée pour valider. |
| **Description** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Gestionnaires (utilisateurs autorisés)** | Sélectionnez l'élément existant correspondant à votre pièce ; plusieurs choix sont possibles. Aucun gestionnaire : modèle proposé à tous. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

# Résoudre les difficultés courantes

### Le bouton indiqué n’apparaît pas
Vérifiez le module actif, votre agence et le statut de la fiche. Consultez les prérequis de la tâche. Transmettez à l’administrateur votre identifiant, la référence concernée et le nom du bouton ; ne transmettez pas votre mot de passe. Un bouton réservé à un autre rôle n’est pas accessible avec votre compte.

### Un champ reste rouge ou refuse la valeur
Relisez le message sous le champ. Vérifiez le format de date, les chiffres, le choix dans la liste et les champs devenus obligatoires après une sélection. Corrigez la valeur puis enregistrez une fois. Une référence déjà utilisée exige de rechercher la fiche existante.

### La liste ou l’état est vide
Effacez la recherche et les filtres, vérifiez l’agence et les dates, puis rechargez. Pour un état, appliquez les paramètres avec son bouton de génération. Une liste vide ne signifie pas que les données ont été supprimées.

### Une erreur apparaît après un encaissement ou une validation
Notez la référence et le message. Consultez le détail, l’historique et le journal concerné avant de réessayer. Sur une installation SQLite, des écritures simultanées peuvent échouer. Une erreur à l’écran ne prouve pas l’absence de mouvement : ne répétez pas un paiement sans contrôle.

### Le document ne sort pas ou le message n’arrive pas
Vérifiez l’aperçu/PDF, les téléchargements et la file d’impression. Pour un e-mail ou SMS, consultez son statut et son erreur. « En attente » ou « envoyé » n’atteste pas à lui seul la réception effective. Demandez au destinataire ou au responsable du service de vérifier.

# Comprendre les termes

### Agence
Site de travail qui limite les données et les opérations visibles. Une entreprise peut posséder plusieurs agences.

### Profil et privilège
Un profil réunit des droits. Un privilège autorise une action précise. Avoir accès à un module ne donne pas automatiquement tous ses droits.

### Brouillon, validation et clôture
Un brouillon est une préparation. La validation applique les effets prévus par la tâche. Une clôture verrouille une période ou une session ; elle ne remplace pas un règlement.

### Historique
Trace des actions sur une fiche : auteur, date et opération. Vérifiez aussi le journal financier quand de l’argent est concerné.

### XAF
Franc CFA d’Afrique centrale. Saisissez un nombre dans les champs monétaires, sans écrire « XAF » dans la valeur.

### Un lot de paie reste Partiel
Ouvrez les opérations du lot et relevez les erreurs. Un cas connu oppose les préfixes autorisés du journal PAIE (42, 43, 44, 66) à une opération 6412 vers 5711. Faites approuver la correction de correspondance/journal ; ne payez pas une seconde fois les salariés. Réessayez seulement les opérations concernées après correction.

### L’import mensuel n’apparaît pas dans mon état hebdomadaire
L’import peut être daté de la fin du mois. Vérifiez la date comptable des opérations et les bornes de l’état ; une période arrêtée plus tôt les exclut.

### Exercice et période clôturée
L’exercice est l’année comptable de référence. Une période clôturée est verrouillée pour les opérations concernées. Une réouverture exige le droit et les contrôles décrits par la procédure ; ne changez pas une date pour contourner le verrouillage.

### Contre-passation
Nouvelle écriture de sens inverse qui corrige une écriture validée tout en conservant la trace. Le brouillon inverse doit être contrôlé puis validé séparément.

### Journal, compte et pièce
Le journal regroupe une catégorie d’écritures. Le compte classe leur nature. La pièce justifie l’opération. Les contraintes du journal et du modèle peuvent limiter les comptes autorisés.
