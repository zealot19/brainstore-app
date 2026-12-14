---
titre: G-Booking · Transport
sous-titre: Manuel utilisateur
accroche: Préparer les voyages, vendre les billets, suivre les bagages et colis, puis rapprocher les caisses.
roles: Exploitation, chefs d'agence, guichetiers, agents colis, caissiers centraux et direction
version: 1.0
date: 14 décembre 2026
---

# Préparer la journée de transport

## Identifier votre rôle

| Rôle | Travail principal |
|---|---|
| Exploitation | Planification, contrôle avant départ, départ et arrivée. |
| Chef d'agence | Véhicules, documents, équipages et suivi de l'agence. |
| Guichetier | Session de caisse, billets et bagages. |
| Agent colis | Enregistrement, expédition, réception et livraison. |
| Caissier central | Contrôle et clôture des journaux de vente. |
| Direction | Rapports et suivi des recettes et départs. |

**Avant de commencer :** lisez le manuel 01. Votre agence de travail doit être correcte ; votre caisse doit vous être attribuée. Les trajets, stations, tarifs, types de colis et véhicules doivent être préparés.

Une journée habituelle suit cet ordre : ouvrir les guichets, enregistrer les ventes et envois, contrôler les départs, expédier les colis, démarrer les voyages, constater les arrivées, remettre les objets, compter puis clôturer les caisses.

# Exploitation et chef d'agence

## Vérifier les références avant de planifier

1. Dans **Configurations**, contrôlez les **Stations** de départ et de destination.
2. Vérifiez les **Trajets** et leurs escales.
3. Contrôlez la **Tarification** et les catégories tarifaires.
4. Vérifiez le **Plan des bus** et les sièges du véhicule.
5. Vérifiez les **Véhicules**, les **Documents** et les **Personnels navigants**.
6. Faites corriger les références manquantes par un utilisateur autorisé.

**Résultat :** les éléments nécessaires apparaissent dans les formulaires de planification et de vente.

## Enregistrer une planification récurrente

1. Ouvrez **Voyages › Planification**.
2. Cliquez sur **Nouveau**.
3. Choisissez le trajet, la catégorie tarifaire et le plan des sièges.
4. Affectez le véhicule prévu, si vous le connaissez.
5. Choisissez les jours de la semaine et les heures de départ et d'arrivée.
6. Renseignez la plage horaire, le type de voyage et la période de validité si utilisés.
7. Cliquez sur **Créer**.

![Planification : liste des créneaux récurrents](img/fr/t-plan-list.png)

![Formulaire d'une planification](img/fr/t-plan-form.png)

**Résultat :** un créneau existe. Ce créneau ne constitue pas encore les voyages datés que les guichetiers vendront.

## Générer les voyages d'une période

1. Dans **Planification**, cliquez sur **Générer les voyages**.
2. Choisissez les dates de début et de fin.
3. Limitez le trajet ou la catégorie si nécessaire.
4. Demandez l'aperçu proposé.
5. Contrôlez les créations annoncées et les éléments ignorés.
6. Validez la génération.
7. Vérifiez les voyages datés dans **Voyages**.

![Génération de voyages à partir des créneaux](img/fr/t-generate.png)

**En cas de problème :** un jour hors validité ou sans créneau ne produit pas de voyage. Vérifiez aussi les voyages déjà créés avant de relancer.

## Préparer un voyage daté

1. Ouvrez **Voyages › Voyages**.
2. Choisissez la date voulue.
3. Ouvrez le voyage par son détail ou son action **Modifier**.
4. Vérifiez trajet, horaires, véhicule, plan, sièges en vente et équipage.
5. Enregistrez les modifications autorisées.
6. Contrôlez le manifeste ou la liste des passagers avant le départ.

![Liste des voyages datés](img/fr/t-trips.png)

**Attention :** modifier un créneau récurrent ne remplace pas la vérification des voyages déjà générés. Contrôlez aussi la cohérence réelle des affectations de véhicules et d'équipages.

## Enregistrer les documents d'un véhicule

1. Ouvrez **Configurations › Documents**.
2. Cliquez sur **Nouveau**.
3. Choisissez le véhicule et le type de document.
4. Renseignez le numéro et les dates demandées.
5. Cliquez sur **Créer**.
6. Vérifiez les documents du véhicule à la date du voyage.

**Résultat :** le contrôle avant départ peut utiliser les documents enregistrés. Les types configurables et les exigences de votre société peuvent compléter les documents historiques.

**En cas de problème :** un document absent ou expiré doit être régularisé dans son registre. Cocher manuellement « Valide » au contrôle ne corrige pas le registre.

## Contrôler et démarrer un voyage

1. Ouvrez **Voyages › Contrôle avant départ**.
2. Choisissez la date et le voyage.
3. Vérifiez l'équipage, les documents, les freins, les roues, les équipements, les feux et l'habitacle.
4. Renseignez chaque contrôle selon l'état constaté.
5. Enregistrez le contrôle.
6. Examinez le verdict et les points bloquants.
7. Utilisez l'action de départ seulement lorsque le contrôle est conforme et que vous avez le droit de démarrer.

**Résultat :** le voyage passe à l'état démarré ; la vente n'est plus celle d'un voyage en attente.

**Attention :** un contrôle dans le logiciel ne remplace pas la vérification physique du véhicule et de ses documents. Ne modifiez pas des réponses pour contourner un blocage.

## Constater l'arrivée et traiter un changement de voyage

1. Dans **Voyages**, recherchez le voyage démarré.
2. Ouvrez **Actions › Terminer (arrivé)**.
3. Confirmez après vérification de l'arrivée réelle.
4. Contrôlez les bagages arrivés et les colis à réceptionner.

**Résultat :** le voyage est **Arrivé** et les objets peuvent poursuivre leur parcours.

Pour un retard, une suspension ou un transbordement, utilisez l'action proposée dans le menu du voyage, indiquez le motif et vérifiez les passagers et le voyage cible avant confirmation. Faites ce traitement avec l'exploitation : ne créez pas un nouveau billet pour masquer un transfert.

# Guichetier : caisse et billetterie

## Ouvrir votre caisse

1. Ouvrez **Trésorerie › Ma caisse**.
2. Choisissez votre guichet si plusieurs caisses vous sont attribuées.
3. Vérifiez le fond de caisse avec l'argent réellement remis.
4. Saisissez le fond et le titre de session si demandés.
5. Validez l'ouverture.

![Ouverture d'une session de guichet](img/fr/t-desk-open.png)

![Session ouverte : théorique et encaissements](img/fr/t-desk-opened.png)

**Résultat :** une session ouverte et son numéro sont affichés.

**En cas de problème :** une caisse absente doit être attribuée par le responsable. Une session ayant atteint sa fin prévue doit être fermée avant d'en ouvrir une nouvelle ; ne modifiez pas le compte d'un collègue pour encaisser à sa place.

## Vendre un billet payé

1. Ouvrez **Billetterie › Vente de billets**.
2. Choisissez la caisse, le trajet, la date et la catégorie.
3. Choisissez le voyage et la destination du passager.
4. Sélectionnez un siège disponible.
5. Renseignez le nom, le téléphone et les informations d'identité demandées.
6. Choisissez le type de voyage et le mode de paiement.
7. Vérifiez le prix et saisissez le montant reçu.
8. Validez la vente avec le bouton d'encaissement affiché.
9. Contrôlez la monnaie et le billet produit.

![Vente : choix du voyage, du siège, du passager et du paiement](img/fr/t-sale-form.png)

**Résultat :** le billet est payé et le siège occupé. Le montant reçu peut être supérieur au prix : rendez la monnaie affichée, sans modifier le tarif.

**En cas de problème :** un autre vendeur peut prendre un siège entre votre sélection et votre validation. Si le siège est refusé, choisissez un autre siège. Une erreur de session impose de vérifier **Ma caisse** avant de recommencer.

## Réserver sans encaisser tout le prix

1. Préparez le voyage, le siège et le passager comme pour une vente.
2. Choisissez l'option de réservation autorisée à votre profil.
3. Renseignez l'avance éventuelle.
4. Vérifiez les conditions et l'échéance affichées.
5. Validez la réservation.
6. Pour le paiement ultérieur, recherchez le billet dans **Billets** et utilisez l'action d'encaissement proposée.

**Résultat :** le billet est **Réservé** tant que son paiement et son état ne correspondent pas à une vente définitive.

**Attention :** une réservation n'est pas une recette entièrement encaissée. Une réservation non honorée peut finir en absence ; ne l'assimilez pas à un passager transporté.

## Retrouver, embarquer ou réimprimer un billet

1. Ouvrez **Billetterie › Billets**.
2. Recherchez le numéro, le nom ou les informations disponibles.
3. Vérifiez le voyage, la date, le siège et le statut.
4. Utilisez **Embarquer** lorsque le passager monte à bord.
5. Utilisez l'action d'impression ou de réimpression pour produire le document.

![Liste des billets et de leurs statuts](img/fr/t-tickets.png)

**Résultat :** l'état d'embarquement est distinct de l'enregistrement d'une vente.

## Annuler ou rembourser un billet

1. Retrouvez le billet et contrôlez le paiement déjà enregistré.
2. Faites vérifier le motif par le responsable autorisé.
3. Utilisez l'action d'annulation et, si autorisé, le parcours de remboursement.
4. Contrôlez la retenue et le montant à rendre selon les règles de la société.
5. Vérifiez l'opération de trésorerie et le statut final.

**En cas de problème :** le droit de vendre ne donne pas forcément le droit d'annuler ou rembourser. Une caisse ou une session nécessaire au remboursement peut aussi manquer. Une réimpression ne doit jamais créer une deuxième vente.

# Bagages

## Enregistrer et charger un bagage

1. Ouvrez **Bagages › Bagages**.
2. Cliquez sur **Nouveau**.
3. Choisissez le voyage.
4. Reliez le billet du voyageur si le bagage accompagne un passager.
5. Vérifiez le propriétaire et le téléphone.
6. Renseignez type, nombre de pièces, poids, valeur et description.
7. Vérifiez le montant, le mode de paiement et la caisse.
8. Cliquez sur **Créer**, puis imprimez l'étiquette ou le ticket prévu.
9. Au chargement effectif, utilisez l'action **Charger**.

![Enregistrement d'un bagage](img/fr/t-bag-step1.png)

![Liste des bagages](img/fr/t-bags.png)

**Résultat :** le bagage est enregistré puis chargé sur le voyage. Un bagage sans billet exige les coordonnées du propriétaire.

## Remettre un bagage arrivé

1. Ouvrez **Bagages › Retrait des bagages**.
2. Recherchez le numéro de bagage, le billet ou le voyageur.
3. Vérifiez que le bagage est arrivé et appartient à la bonne personne.
4. Renseignez l'identité du bénéficiaire dans le parcours de remise.
5. Confirmez la remise une seule fois.

**En cas de problème :** lors du contrôle Amour Mezam, un agent limité à l'agence de destination ne pouvait pas retrouver des bagages enregistrés à l'origine. Si le bagage attendu est absent malgré l'arrivée du voyage, relevez sa référence et contactez l'exploitation ou l'administrateur. N'élargissez pas vous-même votre périmètre et ne créez pas un doublon.

# Agent colis

## Enregistrer un envoi

1. Ouvrez **Colisage › Colis**.
2. Cliquez sur **Nouveau**.
3. Choisissez le trajet et la station de destination.
4. Renseignez l'expéditeur et ses informations d'identité.
5. Renseignez le destinataire et son téléphone.
6. Décrivez le contenu, le type, le nombre de pièces, le poids et l'unité.
7. Indiquez la valeur déclarée et vérifiez le prix.
8. Choisissez le paiement immédiat ou le paiement à l'arrivée proposé.
9. En paiement immédiat, vérifiez votre caisse ouverte.
10. Cliquez sur **Créer** puis imprimez le reçu.

![Enregistrement d'un colis](img/fr/t-parcel-step1.png)

**Résultat :** un numéro unique identifie l'envoi. Utilisez la même référence jusqu'à la remise finale.

## Expédier sur un voyage

1. Ouvrez **Colisage › Expédition**.
2. Choisissez le voyage encore en attente.
3. Cochez les colis effectivement chargés.
4. Vérifiez la destination et le nombre de pièces.
5. Validez l'expédition avant le départ du voyage.

**Résultat :** les colis sont rattachés au voyage et passent à l'état expédié.

## Réceptionner à destination

1. Après l'arrivée du voyage, ouvrez **Colisage › Réception**.
2. Recherchez le voyage ou le colis.
3. Comptez les pièces réellement reçues.
4. Renseignez les pièces reçues, perdues et endommagées.
5. Vérifiez que la somme correspond au nombre de pièces annoncé.
6. Validez la réception.

**Résultat :** le colis réceptionné devient disponible pour la remise, selon son état. Le parcours colis permet l'accès aux envois destinés aux stations de votre agence.

![Suivi des colis par statut](img/fr/t-parcels.png)

## Livrer tout ou partie d'un colis

1. Ouvrez **Colisage › Livraison**.
2. Recherchez le colis réceptionné.
3. Contrôlez le destinataire et sa pièce d'identité.
4. Renseignez la quantité remise.
5. Si le paiement est à l'arrivée, choisissez une caisse ouverte dont vous êtes gestionnaire.
6. Vérifiez les frais à encaisser.
7. Confirmez la remise.
8. Pour une remise partielle, reprenez ensuite la même référence pour les pièces restantes.

**Avant de commencer :** le retrait partiel doit être autorisé dans **Trésorerie › Règles de caisse et retrait**. Les caisses des agences de destination doivent être ouvertes avant les collections.

**Résultat :** chaque remise est enregistrée. L'envoi n'est livré entièrement que lorsque toutes les pièces reçues ont été remises. Dans le parcours à l'arrivée testé, le prix de l'envoi est encaissé au premier retrait, pas une seconde fois au retrait suivant.

**En cas de problème :** une identité vide, une quantité excessive ou une session absente/expirée bloque la remise. Corrigez la cause avant de recommencer. Pour une perte, une détérioration ou une livraison à domicile, utilisez le parcours prévu avec les informations demandées ; une simple note ne remplace pas le changement d'état.

# Caissiers et clôture

## Compter et fermer une session

1. Ouvrez **Ma caisse**.
2. Comparez les derniers encaissements aux justificatifs.
3. Comptez les espèces réellement présentes.
4. Saisissez les quantités dans **Billetage**.
5. Examinez **Théorique**, **Compté** et **Écart**.
6. Choisissez la destination dans **Verser le compté vers**, si un versement est prévu.
7. Renseignez l'observation.
8. Cliquez sur **Fermer la session**.
9. Lisez la boîte de confirmation et confirmez **Fermer**.

**Résultat :** la session est fermée et le comptage enregistré. Un écart peut produire une opération et une demande d'explication selon les règles de la société.

**Attention :** n'ajustez pas artificiellement les quantités pour annuler un écart. Fermer une session et la clôturer après contrôle sont deux étapes distinctes.

## Contrôler et clôturer un journal de vente

1. Connectez-vous avec le compte de caissier central autorisé.
2. Ouvrez **Trésorerie › Journaux de vente**.
3. Retrouvez la session fermée du guichet.
4. Ouvrez son **Journal**.
5. Comparez ventes, paiements, comptage, versement et observation.
6. Traitez les éventuelles demandes d'explication.
7. Utilisez **Clôturer** lorsque le contrôle est terminé.

**Résultat :** la session passe à l'état clôturé. Une réouverture exige le droit correspondant et un motif.

# Direction : rapports et incidents

## Lire un rapport de transport

1. Ouvrez **Statistique** et choisissez l'état utile.
2. Définissez la période et le périmètre d'agence permis.
3. Lancez le rapport.
4. Vérifiez les statuts retenus et la définition des colonnes.
5. Utilisez l'impression ou l'export proposé.

**Attention :** billets vendus, réservations, embarquements et absences ne sont pas des nombres interchangeables. Comparez les statuts avant d'interpréter une recette ou un remplissage.

## Réagir à une erreur ou une impression incertaine

Notez utilisateur, agence, caisse, référence, heure et message. En cas d'erreur technique, vérifiez d'abord si l'objet ou le paiement existe avant de recommencer. Dans l'environnement SQLite de démonstration, des écritures simultanées ont provoqué des erreurs de verrouillage ; faites contrôler la transaction par le responsable plutôt que multiplier les encaissements.

Pour un document annoncé comme envoyé mais non sorti, vérifiez la file d'impression et le papier avant une réimpression. Pour un SMS, le crédit disponible et la configuration du fournisseur conditionnent l'envoi ; l'enregistrement d'un billet ne prouve pas la livraison d'un message au téléphone.
