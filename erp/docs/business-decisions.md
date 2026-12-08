# G-Business — décisions de construction

Source : `Business-Build-Reference` (README, `BUSINESS-BACKEND-DATABASE-SPEC.md`, écrans du prototype).
Règle : quand les écrans et la spécification divergent, l'option la plus moderne.

| Sujet | Spec / écrans | Choix |
|---|---|---|
| Banques, Mobile Money, caisses | Table `biz_treasury` propre au module | **Trésorerie partagée** (`treasury.Treasury`) étendue (usages, RIB, solde d'ouverture, caisse fermée). Chaque mouvement commercial est posté dans le journal de trésorerie commun (source BUSINESS) : un compte bancaire n'existe qu'une fois et son solde est le même dans G-Booking, G-HR et G-Business. |
| Documents | Table unique, tous types | Idem : une table `Document` + lignes, achats et ventes, chaîne par `source`. |
| Seuil d'endettement | Privilège « Dépasser » | Toujours bloquant ; un utilisateur privilégié coche « Forcer » (tracé). Un privilège ne contourne jamais une règle en silence. |
| Prix minimal | Privilège « Vendre sous le minimum » | Même principe : case explicite pour l'utilisateur privilégié. |
| Règlements | Modifiables | Immuables : on invalide (motif) et on ressaisit ; réaffectation d'un dépôt possible. |
| Avoirs | Remboursement ou compensation | Remboursement = règlement inverse ; compensation = règlement « OFFSET » sans mouvement de trésorerie. |
| Chèques et effets | Portefeuille → remis → encaissé | Règlent la facture dès la saisie ; la trésorerie ne bouge qu'à l'encaissement. |
| Factures temporaires | Deviennent définitives | La même ligne change de type et reçoit un vrai numéro de facture (aucune copie). |
| Import G-Booking → ventes | §15.4 | **Non repris** : G-Accounting importe déjà directement les recettes G-Booking ; les importer aussi en factures commerciales les compterait deux fois en comptabilité. |
| Export vers G-Accounting | §15.3 | Implémenté côté G-Accounting (Transactions › G-Business) : ventes, achats, règlements, variation de stock, opérations diverses. Une écriture par document / règlement / opération. |
| Codes de privilèges | — | Codes de la version 2.0.5 conservés (clients, fournisseurs, articles, ventes, achats, caisses, banques) + nouvelles fonctions. |
| Identifiants | bigint | UUID partout (convention de synchronisation multi-sites). |

Données semées par `enable_business` : paramètres fiscaux, numérotation (23 objets), unités, familles, natures d'opérations,
client comptoir CPT, articles système RESART / BAGART / COLART, un magasin principal. Aucun client, fournisseur ni article commercial.

Points ouverts (spec §17.5) : compensation client/fournisseur d'un même tiers, base du précompte, liste des produits soumis à
l'accise, politique de mise à jour du prix d'achat, escompte des effets, rapprochement Mobile Money, facturation électronique.
Non réalisés : exports XLSX/PDF (CSV et impression disponibles), tâches planifiées (génération quotidienne des abonnements,
archivage nocturne, alertes de stock) — les actions existent à la demande.
