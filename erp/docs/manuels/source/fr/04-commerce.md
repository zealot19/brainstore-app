---
titre: G-Business · Commerce et stock
sous-titre: Manuel utilisateur
accroche: Acheter, réceptionner, vendre, encaisser et suivre les stocks sans confondre document commercial et mouvement d'argent.
roles: Acheteur, commercial, vendeur de boutique, magasinier, responsable financier et direction
version: 1.0
date: 14 décembre 2026
---

# Se préparer à travailler

## Reconnaître les étapes du commerce

Lisez le manuel 01 pour la connexion et les listes. Dans **G-Business**, un document décrit l'achat ou la vente ; une livraison fait évoluer le stock ; un règlement fait évoluer la trésorerie et le reste dû. Les documents liés gardent leur origine.

| Rôle | Responsabilité |
|---|---|
| Acheteur | Fournisseurs, demandes, commandes et factures d'achat. |
| Commercial | Clients, devis, commandes, factures et encaissements permis. |
| Vendeur boutique | Panier, encaissement et clôture de la journée de vente. |
| Magasinier | Contrôle des lots, entrées, sorties et inventaire. |
| Finance | Paiements, transferts, banques et caisses. |
| Direction | Rapports, créances, dettes et suivi du stock. |

**Avant de commencer :** clients et fournisseurs doivent exister ; articles, unités, magasins, prix et taxes doivent être préparés. Une caisse ou banque peut exiger que vous soyez son gestionnaire. L'accès au module ne suffit pas toujours à autoriser chaque ressource.

## Identifier le bon document

| Document | Usage |
|---|---|
| Demande | Formaliser un besoin avant commande. |
| Devis | Proposer prix et conditions. |
| Commande | Confirmer les quantités commandées. |
| Livraison | Constater l'entrée ou la sortie des marchandises. |
| Facture | Enregistrer la dette ou la créance. |
| Retour | Constater le retour physique des articles. |
| Avoir | Corriger la valeur financière suivant le parcours autorisé. |

**Attention :** une facture, un règlement et une livraison sont des objets distincts. Ne saisissez pas trois documents indépendants si le parcours de transformation doit les relier.

# Partenaires et articles

## Enregistrer un client ou un fournisseur

1. Ouvrez **Partenaires › Clients** ou **Fournisseurs**.
2. Cliquez sur **Nouveau**.
3. Renseignez le code, la désignation et les coordonnées.
4. Complétez l'agence et les renseignements de facturation demandés.
5. Pour un client, vérifiez les conditions de règlement et le seuil d'endettement autorisé.
6. Cliquez sur **Créer**.
7. Faites vérifier les gestionnaires du partenaire si votre organisation les utilise.

**Résultat :** le partenaire est proposé dans les documents adaptés à son type.

**En cas de problème :** un fournisseur ne remplace pas un client dans une vente. Si un partenaire existe mais n'est pas accessible, vérifiez les droits, son statut et ses attributions avec le responsable.

## Préparer un article vendable

1. Ouvrez **Articles › Articles**.
2. Cliquez sur **Nouveau**.
3. Renseignez une référence unique et une désignation claire.
4. Choisissez le type : marchandise ou service selon le besoin.
5. Choisissez la famille et l'unité.
6. Renseignez les prix et le seuil de stock utiles.
7. Vérifiez les options de péremption, les gammes de prix ou la promotion si utilisées.
8. Cliquez sur **Créer**.

**Résultat :** l'article peut être proposé dans les documents. La création de sa fiche ne constitue pas une entrée en stock.

**Attention :** les prix d'achat et les ventes sous le prix minimal dépendent de privilèges distincts. Une remise à la vente ne modifie pas automatiquement le tarif de référence.

# Acheteur : de la commande à la facture

## Saisir une commande d'achat

1. Ouvrez **Achats › Commandes**.
2. Cliquez sur le bouton de nouvelle commande.
3. Choisissez le fournisseur, l'agence et la date.
4. Sélectionnez le magasin prévu si demandé.
5. Ajoutez les références, quantités, prix unitaires et remises.
6. Vérifiez les taxes, frais et conditions de paiement.
7. Cliquez sur **Créer**.
8. Notez le numéro du document.

**Résultat :** la commande conserve les lignes à réceptionner. Elle ne prouve pas qu'un fournisseur a été payé.

## Créer la livraison depuis la commande

1. Retrouvez la commande.
2. Ouvrez son détail et l'action de transformation vers une livraison.
3. Vérifiez le fournisseur et le magasin.
4. Saisissez les quantités réellement reçues, sans dépasser ce qui reste attendu.
5. Créez le document proposé.
6. Utilisez l'action de livraison/validation quand la réception physique est vérifiée.

**Résultat :** les mouvements de stock sont reliés à la livraison ; les quantités de la commande sont mises à jour.

**En cas de problème :** une réception partielle n'est pas une erreur si elle correspond à la réalité. Ne déclarez pas toute la commande reçue pour accélérer la création de la facture.

## Établir la facture fournisseur

1. Depuis le document source, utilisez la transformation vers une facture lorsqu'elle s'applique.
2. Vérifiez la référence externe du fournisseur et la date.
3. Vérifiez les quantités, les prix et les taxes.
4. Vérifiez le magasin et l'origine des mouvements de stock.
5. Enregistrez la facture.
6. Transmettez sa référence à la finance pour règlement.

![Éditeur d'une facture commerciale](img/fr/c-invoice.png)

**Résultat :** la dette fournisseur et le reste dû sont consultables.

**Attention :** si vous avez seulement le rôle Acheteur, le champ d'avance peut être en lecture seule. Les paiements doivent passer par un utilisateur autorisé aux **Règlements**. Une facture issue d'une livraison ne doit pas être ressaisie comme une nouvelle réception indépendante.

# Commercial : vente et facturation

## Préparer un devis client

1. Ouvrez **Ventes › Devis**.
2. Créez un devis pour le client choisi.
3. Saisissez les articles ou services, quantités et prix.
4. Vérifiez les remises, les taxes, les frais et la durée de validité.
5. Enregistrez le devis.
6. Faites le valider selon votre procédure avant de le transformer.

**Résultat :** une proposition numérotée est disponible pour consultation et impression.

**En cas de problème :** un devis expiré peut être refusé à la validation. Vérifiez les dates plutôt que changer le jour du poste informatique.

## Transformer une vente et suivre son reste dû

1. Retrouvez le document source du client.
2. Choisissez la transformation autorisée vers la commande, la livraison ou la facture.
3. Contrôlez les lignes reprises et les quantités restantes.
4. Enregistrez le nouveau document.
5. Validez le mouvement physique de livraison au moment prévu.
6. Consultez la facture et ses règlements pour connaître le reste dû.

**Résultat :** la chaîne des documents permet de retrouver l'origine de la vente et les opérations déjà réalisées.

**Attention :** un dépassement du crédit client ou un prix sous minimum peut bloquer la vente. Demandez la décision d'un responsable habilité ; ne créez pas un autre client pour contourner le contrôle.

# Vendeur : point de vente

## Faire une vente au comptant

1. Ouvrez **Point de vente**.
2. Vérifiez la caisse choisie.
3. Cliquez sur les articles à ajouter au panier.
4. Réglez les quantités avec **Plus** et **Moins**.
5. Vérifiez le client et choisissez **Comptant**.
6. Saisissez **Montant perçu**.
7. Contrôlez le total, puis cliquez sur **Encaisser**.
8. Remettez la monnaie annoncée et ouvrez le **Ticket** de la vente.

![Point de vente : caisse, articles, panier et encaissement](img/fr/c-pos.png)

**Résultat :** la vente est enregistrée et apparaît dans les ventes du jour. Le serveur contrôle les prix, les quantités et la caisse.

**En cas de problème :** un article sans stock disponible peut être bloqué selon le paramétrage. Si une erreur apparaît après l'encaissement, recherchez d'abord la vente : ne recommencez pas le paiement sans vérification.

## Faire une vente partielle ou à crédit

1. Choisissez le client réel dans le point de vente.
2. Préparez le panier et contrôlez le total.
3. Choisissez **Partiel** ou **Crédit** si votre profil le permet.
4. En paiement partiel, saisissez le montant réellement perçu.
5. Vérifiez la dette laissée au client.
6. Validez, puis conservez la référence pour le règlement ultérieur.

**Résultat :** le montant payé et le reste dû sont distincts.

**Attention :** n'utilisez pas le client comptoir pour une dette qui doit être suivie au nom d'un client identifié.

## Fermer la journée de la boutique

1. Contrôlez les **Ventes du jour** et leurs modes de règlement.
2. Vérifiez les encaissements et les justificatifs.
3. Cliquez sur **Fermer la journée**.
4. Lisez la confirmation et confirmez la fermeture.
5. Faites ensuite le billetage et le versement prévus par votre entreprise.

**Résultat :** la journée de cette caisse est fermée. La fermeture du point de vente ne constitue pas, à elle seule, un comptage physique ni un transfert de fonds.

**En cas de problème :** si une vente reste à corriger après fermeture, prévenez le responsable. Ne changez pas la date pour la faire apparaître dans une autre journée.

# Magasinier : mouvements et inventaire

## Lire le stock disponible

1. Ouvrez **Gestion du stock › Inventaire**.
2. Choisissez le magasin ou filtrez l'article.
3. Examinez les lots, les emplacements et les dates de péremption.
4. Distinguez le stock présent des quantités réservées.
5. Consultez l'historique pour expliquer un mouvement.

![Inventaire et suivi du stock](img/fr/c-stock.png)

**Résultat :** vous savez quelle quantité peut être préparée pour une livraison.

## Enregistrer une entrée ou une sortie manuelle

1. Dans l'inventaire, choisissez l'action **Entrée** ou **Sortie**.
2. Choisissez l'article et le magasin.
3. Renseignez la quantité.
4. Pour une entrée, vérifiez le coût, l'emplacement et la péremption si nécessaires.
5. Pour une sortie, identifiez le lot lorsqu'il est imposé par le parcours.
6. Renseignez un motif compréhensible.
7. Validez et vérifiez le mouvement dans l'historique.

**Attention :** une réception d'achat déjà enregistrée par une livraison ne doit pas être doublée par une entrée manuelle. Une sortie pour casse n'est pas une vente client.

## Enregistrer un inventaire physique ou une transformation

Pour l'inventaire physique, relevez les quantités comptées par article et magasin, utilisez le parcours de comptage puis contrôlez les écarts avant validation. Conservez la feuille de comptage de votre équipe.

Pour une transformation, choisissez l'article et la quantité consommés, puis l'article et la quantité produits dans le magasin concerné. Contrôlez les unités : une transformation enregistre deux mouvements, elle ne renomme pas un article existant.

**En cas de problème :** une quantité insuffisante ou un lot expiré peut bloquer la sortie. Faites vérifier le lot et le droit d'utilisation des articles périmés, sans forcer un stock négatif.

# Finance : règlements et trésorerie

## Encaisser un client ou payer un fournisseur

1. Ouvrez **Règlements clients** ou **Règlements fournisseurs**.
2. Créez un règlement pour le partenaire voulu.
3. Choisissez le type, le mode et la date du règlement.
4. Choisissez la caisse ou banque autorisée.
5. Saisissez le montant réel.
6. Affectez le règlement aux factures et vérifiez les montants par facture.
7. Enregistrez et contrôlez le statut du règlement.
8. Consultez le reçu et le reste dû des factures.

![Règlements fournisseurs : montants et statuts](img/fr/c-settlements.png)

**Résultat :** la dette ou la créance diminue selon le règlement et ses affectations. Un chèque ou un effet peut nécessiter les étapes de remise et d'encaissement prévues.

**En cas de problème :** le compte choisi doit être autorisé pour l'usage et disposer des fonds nécessaires à la sortie. Ne validez pas deux fois un règlement si le résultat de la première demande est incertain.

## Transférer des fonds entre deux comptes

1. Ouvrez **Opérations diverses › Transferts**.
2. Créez une opération avec l'agence et la date.
3. Choisissez **Trésorerie (−)** pour l'origine des fonds.
4. Choisissez **Trésorerie (+)** pour la destination.
5. Renseignez le montant et un libellé précis.
6. Enregistrez le brouillon.
7. Faites **Valider** par le responsable habilité.
8. Vérifiez les deux soldes.

**Résultat :** les fonds diminuent sur l'origine et augmentent sur la destination. Modifier un solde d'ouverture n'est pas un transfert.

## Contrôler une caisse ou une banque

1. Ouvrez la caisse ou la banque dans **Trésorerie**.
2. Consultez son relevé sur la bonne période.
3. Comparez les mouvements aux pièces ou au relevé externe.
4. Utilisez le billetage ou le rapprochement proposé selon le compte.
5. Faites expliquer les écarts avant régularisation.

**Attention :** un solde calculé dans l'application ne prouve pas à lui seul la concordance avec les espèces physiques ou le relevé bancaire.

# Corrections et suivi

## Traiter un retour, un avoir ou une annulation

1. Retrouvez le document d'origine.
2. Examinez ses livraisons, paiements et documents enfants.
3. Choisissez le parcours de retour ou d'avoir adapté au problème.
4. Renseignez le motif et les quantités concernées.
5. Contrôlez les effets sur stock, dette et trésorerie.
6. Faites valider les opérations autorisées.

**En cas de problème :** une facture déjà réglée ou possédant des documents liés peut refuser une annulation directe. Ne supprimez pas un paiement ou un document lié pour éviter ce contrôle ; faites traiter la correction dans l'ordre par la finance.

## Utiliser les abonnements et les rapports

Pour une facturation récurrente, ouvrez **Abonnements**, préparez le contrat, sa période, sa périodicité et ses lignes, puis examinez les factures temporaires avant les factures définitives. Ce parcours doit être paramétré avant d'être utilisé en série.

Pour le suivi quotidien, ouvrez **Statistiques** : ventes, achats, stock, règlements et trésorerie. Choisissez les dates, l'agence et les filtres utiles, puis lancez l'état. Comparez les mêmes périodes et les mêmes statuts avant d'interpréter un total.

**Résultat :** les rapports et documents imprimables reprennent les données enregistrées. La présentation HTML peut être personnalisée par l'administrateur dans le manuel 02.
