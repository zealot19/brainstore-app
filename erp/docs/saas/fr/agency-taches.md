# Tâches entreprise et agence — français

La version Windows interne 2e42361 a validé la connexion employé et la synchronisation des tâches personnelles. L’activation en production nécessite une adresse HTTPS approuvée.


Objectif : créer une entreprise isolée et préparer une agence locale autorisée. Prérequis : session autorisée de l’Administrateur général, coordonnées de l’entreprise, environnement synthétique pour les essais, licences des modules et service de provisionnement actif.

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

## Vérifier le candidat Windows avant installation

L’exécutable actuel est **UNSIGNED INTERNAL UNCONFIGURED** : version interne non signée, non configurée, sans qualification de production. Le commit source `1051bda`, [exécution Windows 50954410009](https://github.com/zealot19/brainstore-app/actions/runs/50954410009), a réussi les contrôles du cycle de vie des services installés et un redémarrage de configuration READY synthétique. Cette simulation n’a pas appairé d’entreprise réelle. Le candidat distribué ne contient pas l’origine du service de production : **l’activation d’une entreprise reste bloquée**. Un parcours Windows réellement appairé par TLS et un véritable redémarrage Windows restent à vérifier.

Réserver ce candidat à un exercice technique autorisé avec des données synthétiques. Ce résultat d’installation ne qualifie pas le travail métier hors ligne. Voir les [preuves mesurées](../essential-verification-2026-12-22.md) et les [notes de packaging Windows](../../windows-agency-packaging.md). Les tâches ci-dessous décrivent l’interface implémentée ; elles ne prouvent pas que ce candidat peut activer une agence.

## Autoriser une installation d’agence en ligne

Objectif : remettre un jeton temporaire à un seul serveur d’agence autorisé. Prérequis : connexion à la bonne URL d’entreprise comme propriétaire ou employé disposant du droit de provisionnement des installations pour cette agence ; MFA terminée lorsqu’elle est requise. Préparer l’agence, les employés affectés et les licences commerciales valides. Conserver un seul serveur actif par agence.

1. Ouvrir **Configuration → Installations locales**, ou l’adresse `/configuration/installations/` précédée du préfixe de l’entreprise.
2. Dans **Ajouter une installation**, choisir **Agence**, vérifier **Validité du code (minutes)** et **Autorisation hors ligne (heures)**, puis saisir **Votre mot de passe**.
3. Cliquer sur **Générer le code**. Sur **Code d’appairage**, vérifier l’entreprise, l’agence, **Adresse de l’entreprise** et l’expiration affichées.
4. Cliquer sur **Copier le code** pour copier le **Jeton de synchronisation à usage unique** complet. Le transmettre en privé à l’opérateur autorisé du serveur. Obtenir séparément le code de licence logiciel authentique par le circuit de remise des licences de l’entreprise.
5. Cliquer sur **Installations locales** pour revenir à la liste.

Résultat : une approbation à durée limitée existe. Le jeton n’est plus affiché après avoir quitté sa page. **Appairée · initialisation requise** signifie que l’enrôlement a eu lieu, mais que le téléchargement initial reste nécessaire ; ce n’est pas l’état READY. Si un jeton expire ou est refusé, faire examiner son état par l’administrateur autorisé. Un caissier ne peut pas autoriser un serveur en empruntant le mot de passe d’un autre compte.

## Vérifier le candidat bloqué sur son serveur Windows — exercice technique uniquement

Prérequis : machine d’essai interne autorisée, candidat pris en charge avec ses sommes de contrôle enregistrées, données synthétiques et droits Windows nécessaires à l’installation. Préserver les données privées existantes avant réparation ou remplacement ; ne pas installer un second serveur actif.

1. Installer le candidat interne approuvé avec son installateur. Sur le serveur d’agence, ouvrir le raccourci de bureau **Brainstore** ou le menu Démarrer **BrainStore Agency → Open Brainstore**.
2. Sur **Connecter votre agence**, lire l’avis. Le candidat non configuré actuel indique que l’adresse du service de l’entreprise manque et que l’activation est bloquée ; aucun formulaire de configuration n’est proposé.
3. Conserver l’avis et la version comme preuves techniques. Demander une version configurée et qualifiée au responsable du déploiement. Ne pas modifier la configuration privée ni inventer une adresse distante pour contourner ce blocage.

Résultat : le comportement d’installation et de configuration du candidat actuel peut être vérifié, mais celui-ci ne peut pas activer une entreprise. Les preuves d’installation et de reprise des services ne remplacent pas un véritable redémarrage Windows, une qualification LAN ou un parcours métier appairé.

## Connecter une version configurée — procédure de qualification contrôlée

Cette tâche concerne une future version remise par l’administrateur avec une origine HTTPS approuvée et vérifiée. Elle fournit les étapes de l’interface pour un essai contrôlé ; elle n’affirme pas que le candidat non configuré distribué peut être activé. Prérequis : approbation de l’agence, jeton complet non expiré, code de licence authentique de l’entreprise, accès internet initial, utilisateurs affectés et destination de sauvegarde protégée. Ouvrir la configuration sur le serveur lui-même ; l’accès distant par le LAN est refusé.

1. Ouvrir **Connecter votre agence**. Si l’avis d’activation bloquée apparaît, arrêter et suivre la tâche précédente.
2. Renseigner **Code de licence du logiciel** et le **Jeton de synchronisation** complet reçus en privé. Le formulaire local comporte deux champs de codes ; l’origine du service est fournie par la version configurée.
3. Cliquer sur **Configurer l’agence** et garder la fenêtre ouverte pendant le téléchargement initial et les vérifications.
4. Continuer uniquement après l’affichage de **Votre agence est prête**. Le service redémarre automatiquement ; cliquer sur **Ouvrir Brainstore** et se connecter avec un compte employé affecté.
5. Vérifier l’entreprise, l’agence et les modules autorisés avant une opération synthétique permise. Vérifier son résultat et son rapprochement avant toute nouvelle tentative.

Résultat : une initialisation réussie crée l’espace local limité à l’agence. L’écran READY ne prouve ni l’exhaustivité financière hors ligne ni la qualification de la version. En cas d’échec, suivre le message affiché et reprendre uniquement par le circuit de configuration pris en charge. Si l’approbation a été consommée, demander un code de renouvellement pour cette même installation ; ne pas créer un serveur doublon ni supprimer les opérations en attente. Résoudre les dépendances/fichiers manquants ou la licence invalide avant de travailler.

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
