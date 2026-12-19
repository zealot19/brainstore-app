# Encaisser et rembourser par Mobile Money

Version 1 — 19 décembre 2026

## Avant de commencer

Utilisez le serveur central. Votre administrateur doit configurer un compte marchand MTN Cameroun approuvé, relié à une trésorerie Mobile Money en XAF. Il vous faut l’affectation comme gestionnaire, l’accès à l’agence et les droits **Mobile Money → Consulter / Demander un paiement**. Les opérations privilégiées exigent la double authentification.

Ce registre comptabilise une recette de trésorerie. Il n’affecte pas automatiquement les fonds à une facture, un billet ou un bulletin de paie. Ne ressaisissez pas les mêmes fonds dans un autre encaissement. Conservez la référence du prestataire pour votre procédure de rapprochement. Un ancien mode Mobile Money saisi manuellement ne devient pas une confirmation du prestataire.

## Demander un paiement

**Objectif :** demander l’autorisation du client et conserver une référence stable en cas de coupure.

1. Ouvrez **Transvia → Trésorerie → Mobile Money**.
2. Choisissez le **Compte marchand**.
3. Saisissez le **Montant XAF**, par exemple **5000**.
4. Saisissez le **Téléphone du payeur**, par exemple **237671234567**. Ne saisissez jamais le code PIN du portefeuille.
5. Cliquez une fois sur **Demander un paiement**. Le client autorise le paiement sur l’interface du prestataire.
6. Retrouvez la demande dans **Demandes récentes** et conservez sa référence.
7. Utilisez **Vérifier** si nécessaire. Le traitement en arrière-plan interroge MTN avec la même référence.

**Résultat :** **En attente** ne comptabilise aucun encaissement. **Confirmé** signifie que le serveur a vérifié un résultat MTN cohérent et comptabilisé une seule recette. Seuls les quatre derniers chiffres du téléphone apparaissent dans le registre.

**En cas de problème :** si l’envoi est incertain, vérifiez d’abord la référence. **Renvoyer la même référence** conserve son identifiant ; ne créez pas une deuxième demande pour remplacer une réponse lente. **À vérifier** exige un contrôle par le responsable financier. Comparez la référence, le montant et la devise au relevé marchand ; ne créez pas une autre recette pour masquer l’écart.

## Demander un remboursement intégral

**Avant de commencer :** il vous faut **Mobile Money → Rembourser**, la double authentification et un produit MTN de remboursement/Disbursement approuvé. Les identifiants d’encaissement seuls ne suffisent pas.

1. Retrouvez l’encaissement confirmé.
2. Saisissez le **Motif du remboursement**.
3. Cliquez sur **Demander le remboursement intégral**.
4. Suivez la référence de remboursement liée et vérifiez le résultat final.

**Résultat :** la recette initiale reste visible. Un remboursement confirmé par MTN produit une seule dépense liée ; la demande initiale devient **Remboursé**. Une confirmation répétée ne débite pas une deuxième fois. Si les fonds ont déjà été utilisés localement, le remboursement réel reste comptabilisé et peut rendre le solde négatif ; rapprochez ce solde avec le relevé marchand.

Les remboursements partiels, l’affectation automatique aux factures/billets et les versements de salaires ne font pas partie de cet écran. Une invalidation manuelle de trésorerie ne peut pas annuler une recette vérifiée par le prestataire.

## Configurer un compte marchand

**Avant de commencer :** un administrateur autorisé doit disposer de l’approbation marchande et du droit **Administration → Paramétrage → Modifier**.

1. Ouvrez **Mobile Money → Configurer un compte marchand**.
2. Renseignez la **Désignation** et la **Trésorerie Mobile Money** de votre société, en XAF.
3. Choisissez la **Plateforme MTN** prévue dans votre contrat.
4. Renseignez les trois identifiants **Encaissement**. Ajoutez les identifiants distincts **Remboursement** uniquement si ce produit est approuvé.
5. Laissez **Activer les demandes réelles** décoché pendant la préparation. Faites vérifier le contrat, le compte, le traitement en arrière-plan et les essais isolés.
6. Après autorisation de mise en service réelle, cochez l’activation puis cliquez sur **Enregistrer**.

**Résultat :** les secrets sont chiffrés et ne sont jamais réaffichés. Lors d’une modification, un champ d’identifiant vide conserve sa valeur actuelle. Un compte ayant des demandes conserve sa trésorerie d’origine. Attribuez les nouveaux droits aux profils nécessaires ; la migration ne les accorde pas automatiquement aux employés.

Orange reste désactivé tant que sa documentation marchande approuvée et ses accès ne sont pas disponibles. Une réponse de test en EUR ne peut pas créditer une trésorerie réelle en XAF. Les essais automatisés utilisent des réponses contrôlées ; ils ne prouvent pas un encaissement ou remboursement réel.
