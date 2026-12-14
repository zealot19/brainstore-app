---
titre: Administration et configuration des documents
sous-titre: Manuel utilisateur
accroche: Préparer la société, donner les bons accès aux employés, personnaliser les documents et suivre les sauvegardes.
roles: Administrateur informatique et responsables autorisés à configurer l'application
version: 1.0
date: 14 décembre 2026
---

# Organiser la mise en service

## Comprendre le rôle de l'administrateur

**Objectif :** préparer les outils des employés sans effectuer leurs opérations à leur place.

L'administrateur crée les comptes, les profils et les agences ; il vérifie les modules installés, les moyens de paiement et les documents. Les responsables métier valident les tarifs, les règles commerciales, les éléments de paie et les comptes comptables.

Lisez d'abord le manuel **01 — Prise en main et Espace personnel**. Les exemples suivants utilisent Amour Mezam. Les identifiants de démonstration ne sont pas des comptes à partager dans une vraie entreprise.

**Avant de commencer :** votre profil doit autoriser les écrans Administration concernés. La qualité de super administrateur et l'accès à la console **Institutions** sont distincts : la console exige une habilitation d'opérateur de plateforme.

## Préparer une société pour le premier jour

1. Ouvrez **Administration › Configuration › Paramétrage**.
2. Contrôlez l'identité de la société et sa devise locale.
3. Créez les agences de travail.
4. Faites installer et activer les modules prévus pour la société.
5. Préparez les profils opérationnels.
6. Créez les comptes et attribuez leurs agences.
7. Faites attribuer les caisses, banques et partenaires aux gestionnaires concernés dans les modules métier.
8. Testez une connexion avec chaque profil avant l'ouverture au personnel.
9. Préparez les formats de documents et les imprimantes de chaque poste.
10. Lancez une sauvegarde et vérifiez sa fin effective.

**Résultat :** un employé se connecte avec son propre compte, voit les écrans de son poste et peut utiliser les ressources qui lui sont attribuées.

# Identité et agences

## Compléter l'identité de la société

**Objectif :** faire apparaître les bonnes coordonnées dans les documents et les écrans.

1. Ouvrez **Configuration › Paramétrage**.
2. Renseignez le nom, la raison sociale et le sigle.
3. Vérifiez le pays, la ville, l'adresse, les téléphones et l'e-mail.
4. Complétez les informations légales demandées par votre entreprise.
5. Ajoutez le logo prévu pour les documents.
6. Vérifiez la devise locale et les options de sécurité.
7. Cliquez sur **Enregistrer**.

**Résultat :** les nouvelles valeurs sont disponibles pour les documents qui utilisent les propriétés de l'entreprise.

**En cas de problème :** la devise locale peut être verrouillée lorsque des écritures comptables existent. Ne changez pas une devise pour corriger un montant ; faites examiner le paramétrage par le comptable.

## Créer une agence

1. Ouvrez **Configuration › Agences**.
2. Cliquez sur **Nouveau**.
3. Indiquez un code court, par exemple `DLA`, et le nom **Douala**.
4. Complétez la ville, le pays et les coordonnées.
5. Cliquez sur **Créer**.
6. Attribuez ensuite cette agence aux utilisateurs qui doivent y travailler.

**Résultat :** l'agence peut être choisie pour les utilisateurs et les opérations compatibles.

**Attention :** créer une agence n'accorde aucun droit aux employés. Un profil, des agences autorisées et parfois une attribution de gestionnaire sont nécessaires ensemble.

## Mettre une agence hors service

1. Recherchez l'agence dans **Agences**.
2. Ouvrez ses **Actions**.
3. Utilisez l'action de désactivation ou fermeture proposée.
4. Lisez la confirmation avant de valider.
5. Vérifiez les comptes dont c'était l'agence principale.

**En cas de problème :** un employé ne peut pas se connecter dans une agence fermée. Préparez son changement d'agence avec le responsable avant la fermeture.

# Profils et utilisateurs

## Créer des profils à partir des modèles

**Objectif :** partir d'un rôle opérationnel existant plutôt que cocher des droits au hasard.

1. Ouvrez **Sécurité › Profils**.
2. Cliquez sur **Modèles de profils**.
3. Examinez les droits du modèle voulu : **GUICHETIER**, **AGENT COLIS**, **COMMERCIAL**, **RESPONSABLE RH**, **COMPTABLE**, etc.
4. Sélectionnez les modèles utiles à votre société.
5. Validez leur création.
6. Si un profil existe déjà, examinez les droits manquants avant d'utiliser la proposition de complément.

![Modèles de profils : examiner les droits avant attribution](img/fr/a-profiles.png)

**Résultat :** les profils sont créés ou complétés. Ils doivent encore être attribués aux utilisateurs.

**Avant de commencer :** les modèles ne proposent que les droits des modules installés. La création des modèles exige aussi le droit de modifier les privilèges des profils.

## Ajuster les privilèges d'un profil

1. Dans **Profils**, trouvez le profil concerné.
2. Ouvrez **Actions › Privilèges**.
3. Dépliez le module puis la fonction voulue.
4. Cochez uniquement les actions nécessaires au poste.
5. Enregistrez la modification.
6. Faites vérifier l'accès par l'utilisateur avec une nouvelle connexion.

**Résultat :** le profil autorise les actions choisies ; il ne modifie pas les agences ni les attributions de caisse.

**Astuce :** séparez la préparation de la paie, son approbation et son paiement. Un acheteur n'a pas forcément besoin du droit de payer un fournisseur.

## Créer un utilisateur

1. Ouvrez **Sécurité › Utilisateurs**.
2. Cliquez sur **Nouveau**.
3. Complétez l'identité et l'e-mail professionnel.
4. Choisissez un identifiant unique.
5. Définissez l'agence principale et les agences autorisées.
6. Attribuez le ou les profils du poste.
7. Choisissez le module ouvert à la connexion si nécessaire.
8. Renseignez un mot de passe initial selon la politique de votre société, ou utilisez le parcours d'activation proposé.
9. Cliquez sur **Créer**.
10. Faites tester l'accès à l'employé.

![Utilisateurs : comptes, profils et agences](img/fr/a-users.png)

**Résultat :** l'utilisateur dispose d'un compte nominatif avec les droits et le périmètre voulus.

**En cas de problème :** un identifiant ou un e-mail déjà utilisé est refusé. Un compte créé sans mot de passe dépend de l'envoi du lien d'activation ; vérifiez la messagerie avant de choisir ce parcours.

## Diagnostiquer un accès refusé

Vérifiez les quatre niveaux dans cet ordre :

| Niveau | Vérification |
|---|---|
| Compte | Actif, non verrouillé et société active. |
| Profil | Module, fonction et action autorisés. |
| Agence | Agence de travail autorisée et en service. |
| Ressource | Caisse, banque ou partenaire attribué à l'employé quand le module l'exige. |

**En cas de problème :** n'accordez pas tous les droits pour faire disparaître un message. Notez l'écran, l'action et l'agence, puis ajustez le niveau réellement manquant.

## Déverrouiller ou désactiver un compte

1. Recherchez le compte dans **Utilisateurs**.
2. Examinez son état et le motif affiché.
3. Utilisez l'action de déverrouillage ou de réactivation si l'accès doit reprendre.
4. Pour un départ de l'entreprise, désactivez le compte et vérifiez ses sessions.
5. Contrôlez les caisses et responsabilités qu'il gérait.

**Résultat :** le compte retrouve l'accès autorisé ou ne peut plus être utilisé, selon l'action choisie.

**Attention :** une désactivation n'est pas une suppression de l'historique métier. Le dernier super administrateur actif ne peut pas être retiré sans remplacement.

# Documents et imprimantes

## Distinguer les réglages des documents

Trois écrans répondent à des besoins différents :

| Écran | Usage |
|---|---|
| **Configuration des documents** | Identité visuelle commune, formats et options d'impression standards. |
| **Mise en page HTML** | Contenu et présentation propres à chaque type de document. |
| **Imprimantes de ce poste** | Choix des imprimantes sur cet ordinateur. |

Un modèle HTML actif contrôle le contenu personnalisé. Si aucun modèle ne s'applique, le document standard reste utilisé.

## Créer une mise en page HTML

1. Ouvrez **Configuration › Mise en page HTML**.
2. Repérez le type de document, par exemple **Billet voyageur** ou **Facture**.
3. Cliquez sur **Créer le modèle HTML**, ou sur **Éditer HTML** si le modèle existe.
4. Rédigez le HTML et le CSS dans **HTML et CSS du document**.
5. Insérez les propriétés voulues depuis la liste de gauche.
6. Examinez l'aperçu avec les données d'exemple.
7. Cliquez sur **Enregistrer**.
8. Ouvrez un vrai document du module et vérifiez son rendu.

**Résultat :** le document réel utilise les propriétés et la présentation enregistrées.

![Éditeur HTML : propriétés, code et aperçu du document](img/fr/a-html-variables.png)

**Astuce :** supprimer `{{ ticket.phone }}` retire le téléphone du billet. Supprimer `{{ contenu }}` évite de réinsérer tout le corps standard. Un champ de facture n'est pas forcément disponible sur un billet : utilisez les propriétés du type choisi.

## Copier une variable, une sélection ou toute la liste

1. Pour une seule variable, cliquez sur l'icône de copie à sa droite.
2. Pour plusieurs variables, cochez les cases correspondantes.
3. Cliquez sur **Copier la sélection (N)**.
4. Pour la liste entière, cliquez sur **Copier toutes les variables**.
5. Pour copier au clavier, ouvrez **Liste à copier**, sélectionnez le texte puis utilisez **Ctrl+C** ou **⌘C**.

**Résultat :** les expressions complètes sont copiées, avec la syntaxe des boucles. **Copier toutes les variables** comprend aussi les groupes repliés.

**En cas de problème :** si la copie automatique est refusée, la liste s'ouvre et le texte est sélectionné pour une copie manuelle. Cliquer sur le nom d'une variable continue à l'insérer dans le code ; l'icône sert à la copier.

## Choisir le papier et le périmètre d'un modèle

1. Ouvrez la fiche du modèle dans **Modèles de documents**.
2. Dans **Paramètres**, indiquez les dimensions physiques voulues.
3. Pour un ticket thermique, utilisez par exemple `largeur_mm=80;hauteur_mm=0;marges=3`.
4. Pour une page A4, utilisez par exemple `largeur_mm=210;hauteur_mm=297;marges=10`.
5. Limitez le modèle à une agence ou à des utilisateurs si nécessaire.
6. Enregistrez, puis vérifiez un aperçu réel et une impression PDF.

**Résultat :** `hauteur_mm=0` adapte la hauteur au contenu. Les dimensions de ces modèles HTML sont définies en millimètres dans les paramètres ; les anciens champs en pixels concernent les modèles historiques.

## Revenir à une présentation précédente

1. Dans l'éditeur, cliquez sur **Versions**.
2. Choisissez la version à restaurer.
3. Confirmez **Restaurer**.
4. Vérifiez le rendu ; une nouvelle version conserve l'opération.

**Attention :** **Restaurer la version enregistrée**, en bas de l'éditeur, annule seulement vos modifications locales. Décocher **Actif** dans la fiche retire le modèle de la sélection ; un autre modèle applicable peut alors prendre sa place.

## Configurer une imprimante sur un poste

1. Sur le poste de travail concerné, ouvrez **Imprimantes de ce poste**.
2. Si votre installation utilise l'agent local, faites-le installer et démarrer par le service informatique.
3. Renseignez l'adresse locale et le code de jumelage fournis.
4. Lancez la connexion depuis le formulaire.
5. Associez chaque type de document à l'imprimante voulue.
6. Faites une impression de contrôle et vérifiez papier, marges et lisibilité.

**En cas de problème :** si l'agent est absent, le navigateur peut proposer sa propre boîte d'impression. Après un envoi dont le résultat est incertain, vérifiez la file et le papier avant de réimprimer.

# Modules, sauvegardes et surveillance

## Consulter les modules installés

1. Ouvrez **Sécurité › Modules**.
2. Contrôlez le statut et la licence de chaque module prévu.
3. Examinez les informations de version et les éventuelles limites.
4. Pour une installation, une mise à jour ou une licence, utilisez uniquement les fichiers et codes transmis par votre fournisseur.

**En cas de problème :** un module absent ou en lecture seule ne se corrige pas en ajoutant des privilèges au profil. Contactez l'administrateur chargé des modules ou le fournisseur.

## Lancer et suivre une sauvegarde

1. Ouvrez **Sécurité › Sauvegardes**.
2. Cliquez sur **Nouvelle sauvegarde**.
3. Choisissez le module et le type : **Données** ou **Fichiers**.
4. Validez la demande.
5. Ouvrez **Tâches en arrière-plan** pour suivre la file.
6. Attendez la fin effective, puis vérifiez le statut de la sauvegarde.
7. Téléchargez l'archive si votre procédure le prévoit.

**Résultat :** une tâche réussie produit une sauvegarde **Terminée**. Une demande en attente ne prouve pas que l'archive est prête.

**En cas de problème :** si la tâche reste en attente, demandez au service informatique de vérifier le traitement des tâches. Si elle échoue, conservez le message exact.

## Préparer une restauration

**Objectif :** restaurer seulement dans le cadre d'une intervention autorisée.

1. Prévenez les utilisateurs et vérifiez quelle société et quel module seront concernés.
2. Examinez la date, la version et le contenu de la sauvegarde.
3. Faites préparer une sauvegarde de sécurité de l'état actuel.
4. Lisez la confirmation de **Restaurer** avant de poursuivre.
5. Après intervention, contrôlez les données et les accès avec les responsables métier.

**Attention :** restaurer remplace des données. Une archive téléchargée et une restauration réussie sont deux vérifications différentes ; faites tester votre procédure de reprise sur un environnement de contrôle.

## Lire l'historique et gérer la messagerie

1. Ouvrez **Surveillance › Historique**.
2. Filtrez par période, utilisateur, module ou action.
3. Relevez la référence de l'objet et le résultat de l'action recherchée.
4. Pour les e-mails externes, ouvrez **Client de messagerie › Serveurs**, puis **Comptes e-mail**.
5. Faites vérifier les paramètres par le responsable de la messagerie avant un essai d'envoi.

**Résultat :** l'historique aide à expliquer ce qui s'est passé. Les messages internes ne nécessitent pas de compte e-mail externe.

**En cas de problème :** l'absence d'un menu dépend des droits. Les réglages de réplication et de serveur doivent rester réservés aux intervenants désignés ; ce manuel ne remplace pas une procédure de déploiement.

# Contrôle de fin de mise en service

Avant de remettre un poste à un employé, vérifiez sa connexion, son agence, ses écrans, sa caisse éventuelle, l'aperçu d'un document et sa déconnexion. Donnez-lui le manuel correspondant à son rôle et un interlocuteur pour les anomalies.
