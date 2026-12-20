# Reprendre une vente comptoir après une coupure

Version 1 · 20 décembre 2026

Objectif : retrouver le panier enregistré et vérifier si un encaissement interrompu a déjà abouti.

Préparation : votre compte caissier, droit **BUSINESS.point_de_vente.sell**, agence et caisse autorisées. Le serveur d'agence et le réseau local doivent fonctionner. Il ne s'agit pas d'une application utilisable sans serveur dans le navigateur.

1. Ouvrez **Commerce → Point de vente** et choisissez votre caisse.
2. Ajoutez les articles, le client et le règlement. Attendez le statut **Panier enregistré sur le serveur** avant de quitter. Les modifications sont envoyées environ une demi-seconde après la saisie si la connexion fonctionne.
3. Cliquez une fois sur **Encaisser**. Conservez la même référence tant que le résultat est incertain.
4. Après une coupure, ouvrez la même caisse avec le même compte. Le panier enregistré revient. Une saisie faite juste avant la coupure peut ne pas avoir été enregistrée.
5. Si la vente a abouti, son numéro et **Ouvrir le ticket** apparaissent. Imprimez ce ticket existant. Le panier terminé est verrouillé.
6. Si le panier reste ouvert, vérifiez son contenu et renvoyez la même vente. Une répétition identique retrouve le document d'origine sans recréer facture, sortie de stock, règlement ou compteur journalier.
7. Utilisez **Nouvelle vente** après avoir résolu le résultat précédent. Confirmez l'abandon d'un panier ouvert. **Vider** ne permet pas d'annuler une vente terminée.

Une référence réutilisée avec des valeurs différentes est rejetée. Rechargez si le statut indique une vente terminée ou modifiée. Évitez plusieurs onglets pour le même compte et la même caisse. Les corrections métier passent par l'annulation et le remboursement habituels, pas par une nouvelle vente.

Le brouillon appartient au caissier. L'accès aux ventes journalières suit les droits normaux. La reprise dépend de la base de données locale : prévoyez une alimentation secourue et des sauvegardes. Les reçus techniques de reprise restent dans cette base d'agence ; ils ne constituent pas un mécanisme de bascule vers un autre serveur.

Les identifiants techniques de reprise sont exclus de la restauration de module et de la réplication pour préserver leurs références existantes. La sauvegarde de secours doit inclure la base entière.
