# Tâches entreprise et agence — français

Pour générer les licences, choisir leurs dates et retrouver un code perdu, consultez [Générer les licences des modules](generer-licences-modules.md).

## Créer une entreprise (interface implémentée)

1. Ouvrir `/platform/`, puis cliquer sur **Créer une entreprise**.
2. Renseigner **Nom de l'entreprise**, **Code de l'entreprise**, **Adresse de l'entreprise**, **Ville du siège**, **Identifiant de l'administrateur**, **E-mail de l'administrateur** et **Nom de l'administrateur**. L’adresse est le préfixe unique souhaité, jamais un nom de base de données.
3. Vérifier **Configuration du pays** (Cameroun), **Langue initiale** et **Modules demandés**. Administration est inclus ; les modules commerciaux conservent leur activation par licence. Vérifier XAF, +237, neuf chiffres et Africa/Douala affichés au-dessus du formulaire.
4. Cliquer sur **Créer l'entreprise**. Dans la liste, cliquer sur **Détails** pour suivre le provisionnement. La soumission du formulaire ne prouve pas que l’entreprise est prête.

Résultat : un traitement prépare la base séparée et le propriétaire initial ; l’activation dépend de sa validation. En cas d’adresse/code refusé, corriger l’erreur affichée. En cas d’échec ou d’attente prolongée, demander à l’opérateur autorisé d’examiner ce même traitement ; ne pas créer un doublon. Faire valider les références de paie avant toute paie réelle.

## Activer le compte administrateur (interface implémentée)

Prérequis : invitation privée, non expirée, avec le préfixe de la bonne entreprise.

1. Ouvrir l’invitation et vérifier le nom d’entreprise sur **Activer mon compte**.
2. Saisir **Nouveau mot de passe** et **Confirmer le mot de passe**.
3. Cliquer sur **Activer mon compte**, puis suivre les exigences d’authentification affichées, dont la MFA lorsqu’elle est demandée.

Résultat : l’unique propriétaire désigné choisit son mot de passe. Si l’entreprise est incorrecte, cesser d’utiliser le lien. Si l’invitation est expirée ou utilisée, demander son remplacement à l’administrateur autorisé ; ne pas emprunter un autre compte.

## Autoriser une installation d’agence en ligne

Objectif : remettre un jeton temporaire à un seul serveur d’agence autorisé. Prérequis : connexion à la bonne URL d’entreprise comme propriétaire ou employé disposant du droit de provisionnement des installations pour cette agence ; MFA terminée lorsqu’elle est requise. Préparer l’agence, les employés affectés. Conserver un seul serveur actif par agence.

1. Ouvrir **Configuration → Installations locales**, ou l’adresse `/configuration/installations/` précédée du préfixe de l’entreprise.
2. Dans **Ajouter une installation**, choisir **Agence**, vérifier **Validité du code (minutes)** et **Autorisation hors ligne (heures)**, puis saisir **Votre mot de passe**.
3. Cliquer sur **Générer le code**. Sur **Code d’appairage**, vérifier l’entreprise, l’agence, **Adresse de l’entreprise** et l’expiration affichées.
4. Cliquer sur **Copier le code** pour copier le **Jeton de synchronisation à usage unique** complet. Le transmettre en privé à l’opérateur autorisé du serveur. Obtenir séparément le code de licence logiciel authentique par le circuit de remise des licences de l’entreprise.
5. Cliquer sur **Installations locales** pour revenir à la liste.

Résultat : une approbation à durée limitée existe. Le jeton n’est plus affiché après avoir quitté sa page. **Appairée · initialisation requise** signifie que l’enrôlement a eu lieu, mais que le téléchargement initial reste nécessaire ; ce n’est pas l’état READY. Si un jeton expire ou est refusé, faire examiner son état par l’administrateur autorisé. Un caissier ne peut pas autoriser un serveur en empruntant le mot de passe d’un autre compte.

## Installer le logiciel universel et activer les modules

1. Sur le serveur neuf, lancez le programme Windows universel avec les droits administrateur. Dans **BrainStore HTTPS uplink**, saisissez l’origine HTTPS fournie par votre organisation, sans chemin, par exemple `https://erp.example.com`.
2. Terminez l’installation et ouvrez **Connecter votre agence**. Vérifiez l’adresse affichée, saisissez le **Code de licence du logiciel** et le **Jeton de synchronisation**, puis cliquez sur **Configurer l’agence**. L’initialisation nécessite une connexion et un employé affecté.
3. Lorsque **Votre agence est prête** apparaît, ouvrez BrainStore. Administration est incluse. Les droits du compte employé continuent de déterminer les écrans accessibles.
4. Pour activer un module, ouvrez le catalogue **Modules**, choisissez **Saisir la licence** et connectez-vous comme propriétaire de l’entreprise en ligne. Dans **Catalogue des modules**, vérifiez le nom de l’agence, sélectionnez le module et saisissez son code éditeur. Cliquez sur **Activer ou renouveler**. L’agence reçoit l’autorisation lors de la synchronisation.
5. Pour une installation existante, conservez les données et utilisez la procédure de maintenance. Le nouvel installateur est réservé aux installations neuves.

## Respecter les limites financières locales

Utiliser le **SaaS en ligne** pour la comptabilité et les écritures financières du commerce ou de la paie. La comptabilité locale est bloquée ; les écritures financières locales du commerce et de la paie sont restreintes. L’état READY ou une licence valide n’autorise pas à contourner ces limites. Le rapprochement financier hors ligne de tous les modules reste non qualifié.

La création de nouveaux clients partagés et les modifications de fidélité globale sont indisponibles localement. Une vente pour un client identifié qui devrait attribuer des points de fidélité est refusée et annulée transactionnellement ; réaliser cette tâche dans le SaaS en ligne. Ne pas supposer que tous les parcours Booking fonctionnent hors ligne.

Utiliser l’application locale uniquement pour les tâches expressément permises à l’employé et à son agence. Garder la même adresse locale approuvée lorsque la connexion change. Un paiement par un opérateur externe reste en attente jusqu’à vérification. Dans **Installations locales** en ligne, consulter **Dernier contact** et **Opérations en attente** : ces dernières valeurs reçues ne prouvent pas qu’un serveur déconnecté n’a plus de travail en attente. Après reconnexion, rapprocher les UUID sources, la caisse, le stock et les fichiers au lieu de ressaisir une vente. Un export cloud ne récupère pas une vente restée uniquement sur un disque local perdu.

## Renouveler ou révoquer sans perdre les opérations en attente

Prérequis : administrateur d’entreprise ou opérateur autorisé, mot de passe actuel et MFA requise ; sauvegarde protégée et plan de rapprochement avant remplacement.

1. Dans **Installations locales**, repérer le bon serveur et la bonne agence.
2. Pour renouveler le même serveur, cliquer sur **Renouveler l’accès**, renseigner **Votre mot de passe** et **Motif**, puis cliquer sur **Générer le code**. Remettre le nouveau jeton à usage unique en privé par la procédure de récupération contrôlée.
3. Pour révoquer, cliquer sur **Révoquer**, lire l’avertissement sur les opérations en attente, renseigner **Votre mot de passe** et **Motif**, puis cliquer sur **Révoquer**. **Annuler** revient à la liste sans soumettre l’action.

Résultat : le renouvellement cible le même serveur ; l’ancien accès cesse lors de l’utilisation du code de renouvellement. La révocation est reçue au prochain contact ; un serveur déconnecté peut garder son accès local jusqu’à l’expiration de son autorisation. Préserver et rapprocher le travail en attente, puis neutraliser l’ancien serveur avant remplacement. Ne pas remplacer une clé publique épinglée pour contourner une autorisation refusée.

Dépannage : si l’application locale est inaccessible, faire vérifier l’alimentation, le LAN et l’état des services par l’opérateur du déploiement. Si un module est bloqué, utiliser son parcours dans l’entreprise en ligne et faire vérifier la licence et les opérations locales autorisées. Versions incompatibles, fichiers manquants et conflits conservés nécessitent la procédure de récupération prise en charge, sans effacement des opérations locales.

Si des opérations en attente portent le statut **BLOCKED**, elles restent non synchronisées et doivent être examinées par un opérateur autorisé. Préserver la file et ses UUID sources ; ne pas la vider ni ressaisir les opérations. Un ancien ensemble financier non pris en charge ou son mouvement de caisse associé met tous les envois du nœud en quarantaine pour examen. La file entière est conservée sans accusé de réception ; les autres nouveaux envois attendent également cet examen. Ce travail ne constitue pas une qualification métier sur Windows.

Acceptation et preuves : [dossier QA](../qa/README.md). Parcours métier détaillés et séparation des rôles : [plan QA](../../qa-handoff/TEST-PLAN.md). Export, migration et assistance disposent de guides distincts.

Sources d’interface vérifiées le 22 décembre 2026 : `apps/agency/setup_views.py`, `apps/agency/templates/agency/{setup,installations,pairing_offer,installation_action}.html`, `apps/agency/{forms,views,enrollment}.py` et les raccourcis de l’installateur Windows. Revalider ce guide technique sur la version configurée exacte avant remise aux opérateurs.
