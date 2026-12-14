---
titre: G-HR & Payroll · Ressources humaines et paie
sous-titre: Manuel utilisateur
accroche: Tenir les dossiers salariés, traiter les événements RH et séparer calcul, approbation, paiement et clôture de la paie.
roles: Responsable RH, direction, comptable et responsable financier
version: 1.0
date: 14 décembre 2026
---

# Répartir les responsabilités

## Comprendre le cycle de paie

**Avant de commencer :** lisez le manuel 01. Le salarié consulte ses propres informations dans l'Espace personnel ; il ne doit pas recevoir les droits d'administration de tous les dossiers RH.

| Intervenant | Responsabilité habituelle |
|---|---|
| Responsable RH | Dossiers, contrats, congés, absences, éléments de paie et simulation. |
| Direction | Contrôle et validation des bulletins. |
| Comptable | Préparation des ordres de paiement et import comptable. |
| Finance | Disponibilité des fonds et validation des paiements. |
| Salarié | Demande de congé, consultation de son bulletin et suivi personnel. |

Un bulletin **Simulé** est un calcul à contrôler. Un bulletin **Validé** est approuvé. Son **Règlement** indique si son net est payé. Une période **Clôturée** verrouille le cycle et réalise les traitements de clôture. Ces quatre notions ne sont pas interchangeables.

# Préparer les références RH

## Contrôler les paramètres avant la première paie

1. Ouvrez **Configurations › Paramétrage** dans G-HR & Payroll.
2. Faites vérifier les périodes, les règles de congé et les options de paie par le responsable métier.
3. Vérifiez les **Départements**, **Postes**, **Grades** et la **Grille salariale**.
4. Vérifiez les **Types de contrat** et les **Emplois du temps**.
5. Faites contrôler **Assiettes de salaire**, **Avantages de salaire**, **Retenues sur salaire**, **Barèmes** et **Réglementations**.
6. Vérifiez les organismes bénéficiaires dans **Partenaires**.
7. Vérifiez les caisses, banques et comptes comptables associés aux paiements.

**Résultat :** les calculs utilisent les références validées par votre entreprise.

**Attention :** les taux et formules livrés ou utilisés dans une démonstration ne constituent pas une validation réglementaire. Toute modification de règle de paie doit être contrôlée avant recalcul des bulletins.

## Préparer les postes et l'organisation

1. Dans **Départements**, créez les services utiles et leurs rattachements.
2. Dans **Postes**, indiquez la fonction, le département et la catégorie correspondante.
3. Associez l'emploi du temps prévu si nécessaire.
4. Vérifiez les catégories et leurs minima avant de les utiliser dans les contrats.

**En cas de problème :** une catégorie ou un poste absent dans un contrat doit être créé par un utilisateur autorisé. Ne choisissez pas une catégorie approximative pour terminer la saisie.

# Responsable RH : dossiers et contrats

## Créer une personne

1. Ouvrez **Ressources humaines › Personnel**.
2. Cliquez sur **Nouveau**.
3. Renseignez l'identité, la naissance et les coordonnées.
4. Vérifiez le matricule proposé.
5. Complétez les informations de famille et d'affiliation nécessaires.
6. Ajoutez les pièces prévues par votre procédure dans les sections proposées.
7. Cliquez sur **Créer**.

**Résultat :** le dossier de la personne existe. Il faut encore enregistrer son contrat pour la paie des employés.

## Enregistrer le contrat de travail

1. Ouvrez **Ressources humaines › Personnel employé**.
2. Cliquez sur **Nouveau**.
3. Choisissez la personne et le type de contrat.
4. Renseignez l'embauche, le début et la fin éventuelle.
5. Choisissez l'agence, le département, le poste, la catégorie et le grade.
6. Saisissez la rémunération et les informations de temps de travail demandées.
7. Choisissez le mode de paiement et la trésorerie correspondante.
8. Renseignez les avantages permanents autorisés.
9. Cliquez sur **Créer** et examinez les avertissements.

![Personnel employé : liste des contrats de travail](img/fr/h-contracts.png)

**Résultat :** le contrat actif peut être retenu dans le calcul de la paie de sa période d'activité.

**En cas de problème :** des dates incohérentes, un contrat incompatible ou une trésorerie manquante peuvent être refusés. Lisez les messages avant d'ajouter un second contrat pour la même période.

## Ouvrir le dossier salarié et permettre le libre-service

1. Ouvrez **Dossier salarié** et choisissez la personne.
2. Examinez identité, contrat, famille, documents et historique disponibles.
3. Faites vérifier le rapprochement entre le compte utilisateur et cette personne.
4. Vérifiez notamment l'adresse professionnelle commune quand elle est utilisée pour le rapprochement.
5. Faites tester **Mes congés** et **Mes bulletins** au salarié.

**Résultat :** l'employé accède à ses propres informations. Le compte utilisateur et le dossier RH sont deux enregistrements distincts ; créer l'un ne suffit pas à créer l'autre.

## Gérer les autres catégories de personnel

Dans **Personnel extérieur**, renseignez l'organisme ou la personne, la mission, les dates et les conditions de rémunération. Dans **Stagiaires**, renseignez la convention, l'école, le thème, les dates et la gratification éventuelle. Vérifiez les états actif/terminé et les dates avant de préparer leurs paiements.

**Attention :** une convention de stage ou une prestation extérieure ne doit pas être enregistrée comme un contrat salarié uniquement pour faire apparaître une personne dans une liste.

# Responsable RH : événements du mois

## Examiner et approuver une demande de congé

1. Ouvrez **Ressources humaines › Congés**.
2. Retrouvez la demande **En attente**.
3. Contrôlez le contrat, les dates, le type, le solde et le nombre de jours.
4. Vérifiez l'allocation et son mode de paiement si concernés.
5. Utilisez **Valider** pour accepter, ou **Rejeter** avec le motif demandé.
6. Vérifiez le nouveau statut et informez le salarié selon votre procédure.

![Congés : demandes et états](img/fr/h-leaves.png)

**Résultat :** la demande passe au statut correspondant à votre décision. Une validation RH ne prouve pas encore le versement de l'allocation.

**Attention :** dans le calcul actuel des jours de congé, les dimanches et les jours non ouvrables enregistrés sont exclus ; le samedi compte. Contrôlez donc les dates et les jours non ouvrables de la société.

## Enregistrer une absence, une suspension ou un jour non ouvrable

1. Ouvrez l'écran correspondant dans **Ressources humaines**.
2. Choisissez le contrat et les dates concernés.
3. Précisez le motif et les options de rémunération ou de retenue proposées.
4. Vérifiez la période de paie affectée.
5. Enregistrez et contrôlez le résultat avant de simuler.

**En cas de problème :** une période clôturée peut interdire la modification. Faites examiner la correction par le responsable de la paie ; ne reportez pas artificiellement un événement dans un autre mois.

## Enregistrer une mission ou une formation

1. Ouvrez **Missions** ou **Formations**.
2. Choisissez la personne ou le contrat.
3. Renseignez les dates, le lieu et l'objet.
4. Pour une mission, vérifiez les frais et leur mode de paiement.
5. Pour une formation, vérifiez les coûts et les informations de suivi.
6. Enregistrez puis utilisez les actions de validation, paiement ou fin réellement proposées.

**Résultat :** l'événement conserve sa trace et peut être repris par les rapports ou traitements associés.

## Traiter un changement de carrière ou un départ

Pour une promotion ou un transfert, utilisez **Promotions** ou **Transferts**, renseignez les nouvelles affectations et la date d'effet, puis appliquez l'événement avec le droit prévu. Vérifiez le contrat après application.

Pour une suspension ou une fin de contrat, ouvrez les actions du contrat, indiquez les dates et motifs, puis contrôlez son état. Le **Solde de tout compte** proposé est une estimation à examiner ; les paiements effectifs et le dernier bulletin restent à traiter.

# Préparer le calcul de paie

## Attribuer les éléments de paie

1. Ouvrez **Paie › Éléments de paie**.
2. Choisissez le mois pour les éléments variables.
3. Choisissez le mode d'attribution par personnel ou par élément.
4. Sélectionnez les contrats ou rubriques concernés.
5. Renseignez les montants autorisés.
6. Enregistrez les attributions.
7. Vérifiez qu'un élément permanent n'est pas ajouté une seconde fois comme variable sans raison.

**Résultat :** les rubriques sont disponibles pour la prochaine simulation de la période.

## Enregistrer un prêt ou une avance

1. Ouvrez **Paie › Prêts / Avances**.
2. Créez la demande pour le contrat concerné.
3. Renseignez montant, avance éventuelle, début et durée de remboursement.
4. Vérifiez l'échéancier et la trésorerie de versement.
5. Enregistrez, puis faites approuver selon les droits et procédures.
6. Vérifiez les retenues dans les bulletins et leur traitement à la clôture.

**Attention :** approuver un prêt, verser les fonds et constater ses remboursements sont des étapes différentes. Le simple échéancier ne prouve pas que l'argent a été remis.

## Simuler les bulletins du mois

1. Ouvrez **Paie › Salaires**.
2. Sélectionnez la période.
3. Choisissez les filtres utiles à votre périmètre.
4. Lancez la simulation proposée.
5. Consultez les avertissements et les effectifs calculés.
6. Ouvrez **Bulletin** sur plusieurs salariés représentatifs.
7. Vérifiez jours payés, gains, retenues, charges et net.
8. Corrigez les données sources avant de recalculer les bulletins encore simulés.

![Salaires : période, bulletins et actions de validation](img/fr/h-payroll.png)

**Résultat :** les bulletins sont **Simulés**. Ils ne sont ni approuvés ni payés.

**En cas de problème :** si une personne manque, vérifiez contrat, dates d'activité, agence, filtres et période. Si un avertissement d'affiliation apparaît, contrôlez le dossier plutôt que considérer le bulletin comme prêt.

# Direction : approuver et diffuser

## Valider les bulletins contrôlés

1. Connectez-vous avec le compte habilité à approuver.
2. Ouvrez **Paie › Salaires** sur le mois voulu.
3. Examinez les totaux et les bulletins.
4. Cochez les bulletins à valider si vous voulez limiter l'action.
5. Cliquez sur **Valider**.
6. Lisez la confirmation, notamment le nombre de bulletins concernés.
7. Confirmez et vérifiez le statut **Validé**.

**Attention :** sans sélection, certaines actions concernent tous les bulletins correspondants de la période. Vérifiez la confirmation avant de poursuivre.

**Résultat :** les salariés peuvent consulter leurs bulletins validés dans **Mes bulletins**. L'approbation ne règle pas les salaires.

## Imprimer ou corriger un bulletin

Pour un seul bulletin, cliquez sur **Bulletin** puis **Imprimer** dans son aperçu. Pour un lot, utilisez **Imprimer les bulletins** sur la période et le périmètre voulus.

Une correction d'un bulletin validé exige le parcours d'invalidation autorisé, puis recalcul et nouvelle validation. Un bulletin déjà lié à un paiement ou à une période clôturée peut refuser cette opération. Faites traiter les dépendances par le responsable ; ne créez pas un deuxième bulletin pour corriger le premier.

# Comptable et finance : payer

## Préparer les paiements depuis la paie

1. Avec le compte de préparation autorisé, ouvrez **Paie › Paiements**.
2. Cliquez sur **Générer depuis la paie**.
3. Choisissez la période contrôlée.
4. Lancez la génération.
5. Examinez les brouillons : salaires regroupés, organismes et autres dépenses proposées.
6. Contrôlez bénéficiaires, modes, comptes et montants avant transmission à la finance.

**Résultat :** des ordres de paiement sont préparés. Les bulletins peuvent afficher un règlement en cours ; cela ne prouve pas un paiement validé.

## Valider les paiements avec la finance

1. Connectez-vous avec le compte habilité au paiement.
2. Ouvrez le brouillon de paiement.
3. Contrôlez son bénéficiaire, les bulletins liés et le montant.
4. Vérifiez la trésorerie et les fonds réellement disponibles.
5. Cliquez sur **Valider**, puis confirmez.
6. Contrôlez le numéro de pièce, l'opération de trésorerie et le règlement des bulletins.

![Paiements : bénéficiaires, montants et validation](img/fr/h-payments.png)

**Résultat :** le paiement est validé ; les bulletins associés passent au règlement **Réglé** selon le parcours.

**En cas de problème :** un solde insuffisant bloque la sortie. Faites approvisionner le compte avec un transfert autorisé avant de reprendre. La séparation approbateur/payeur peut aussi refuser le paiement par la personne ayant validé les bulletins.

## Clôturer la période de paie

1. Vérifiez que les bulletins de la période sont validés.
2. Contrôlez les paiements et événements restant à traiter.
3. Vérifiez les retenues de prêts et allocations rattachées à la paie.
4. Cliquez sur **Clôturer la période** avec le compte autorisé.
5. Lisez la confirmation et contrôlez le statut final.

**Résultat :** la période et ses bulletins sont clôturés ; les traitements de clôture des prêts et événements concernés sont réalisés.

**Attention :** paiement et clôture sont distincts. Ne clôturez pas simplement parce que le calcul est terminé. Une réouverture peut être refusée lorsque des bulletins ont déjà été réglés ; faites examiner toute correction par les responsables RH, finance et comptabilité.

# Rapports et problèmes courants

## Préparer un état RH ou de paie

1. Ouvrez **Rapports**.
2. Choisissez **Fiche de présence**, **Fiche de paie**, **Fiche des dépenses**, **Liste du personnel** ou **Télé-déclaration**.
3. Renseignez mois, année, période et filtres demandés.
4. Lancez l'état.
5. Vérifiez les données et les statuts avant impression ou export.

**Attention :** une télé-déclaration exportée doit être contrôlée par le responsable avant transmission à un organisme. Ce manuel décrit l'application, pas les obligations déclaratives de votre société.

## Traiter un écart entre paie, paiement et comptabilité

Comparez le mois, le périmètre, le statut du bulletin et son règlement. Transmettez au comptable les références des paiements validés. Un import comptable partiel n'annule pas un paiement effectué : il faut examiner l'écriture rejetée, pas payer une seconde fois.

Lors du contrôle Amour Mezam, une écriture de paiement d'impôts restait en brouillon parce que ses comptes ne satisfaisaient pas la règle du journal PAIE. Le comptable doit examiner la correspondance compte/journal avant validation. Le manuel 06 explique comment suivre un lot partiel.
