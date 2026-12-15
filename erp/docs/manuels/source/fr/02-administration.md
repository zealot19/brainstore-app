---
titre: Pilotis · Administrer les postes et les accès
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

## PIL-04 — Diagnostiquer un bouton ou une agence absents

**Pour :** Administrateur habilité

**Objectif :** Trouver le niveau d’accès manquant sans accorder tous les droits.

**Avant de commencer :** Demandez utilisateur, tâche, agence, référence et message exact. Ne demandez pas son mot de passe.

1. Ouvrez **Sécurité › Utilisateurs** et retrouvez la personne.
2. Ouvrez **Voir les droits effectifs**.
3. Vérifiez module, fonction et commande demandés.
4. Ouvrez **Modifier › Accès** pour contrôler profils et agences attribués.
5. Pour un guichet, contrôlez ses **Gestionnaires** dans la fiche de caisse ; pour un journal, ses utilisateurs autorisés.
6. Contrôlez le statut de la pièce et les prérequis de la tâche : une action peut être masquée dans un état incompatible.
7. Corrigez uniquement l’attribution approuvée et faites réessayer la même tâche.


**Résultat :** La cause est identifiée : droit, agence, ressource, état ou module indisponible.

**En cas de problème :** Un administrateur de société ne possède pas nécessairement l’habilitation de console Institutions. Une erreur technique persistante doit être transmise avec référence et heure, pas contournée par un profil universel.

## PIL-V01 — Consulter : Aperçu — Modèles de documents

**Pour :** Administrateur habilité

**Objectif :** Retrouver le document ou l'historique lié à la bonne fiche, sans ressaisir ses données.

**Avant de commencer :** Vous pouvez consulter la fiche dans son agence et ouvrir ce document. Préparez sa référence exacte.

1. Ouvrez **Configuration › Modèles de documents**.
2. Recherchez le nom ou le numéro de la fiche concernée.
3. Sur sa ligne, ouvrez le menu **•••**.
4. Cliquez sur **Aperçu**.
5. Contrôlez la référence, le nom et les dates du document avant d'utiliser ses chiffres.
6. Cliquez sur **Imprimer** dans le document si vous devez le remettre sur papier ou en PDF.
7. Vérifiez le document produit et classez-le avec la référence d'origine.


**Résultat :** Le document ouvert correspond à la fiche choisie. Une consultation ou une impression ne modifie pas son état ni son règlement.

**En cas de problème :** Si le document est vide, vérifiez la référence et les dates. Si le bouton manque, vérifiez le droit et l'état de la fiche. Pour un problème d'impression, contrôlez le PDF ou la file d'attente avant de recommencer.

# Quand la situation se présente

## PIL-01 — Préparer les rôles d’une nouvelle équipe

**Pour :** Administrateur habilité

**Objectif :** Créer des profils de métier avant de distribuer les comptes.

**Avant de commencer :** Les modules utiles sont installés. Vous pouvez créer des profils et modifier leurs privilèges. La liste des responsabilités est approuvée.

1. Ouvrez **Sécurité › Profils**.
2. Cliquez sur **Modèles de profils**.
3. Dépliez **Aperçu des droits** du rôle à créer.
4. Cochez uniquement les rôles utiles ; exemple : guichetier, responsable RH, comptable.
5. Si le profil existe et des droits manquent, examinez **Droits manquants**, puis cochez **Compléter** seulement si approuvé.
6. Cliquez sur **Créer / compléter les profils cochés**.
7. Retrouvez les profils créés et contrôlez leurs **Privilèges**.


**Résultat :** Les profils sont disponibles pour les utilisateurs. Un modèle existant n’est pas écrasé ; Compléter ajoute les droits manquants sans supprimer les droits personnalisés.

**En cas de problème :** Aucun modèle : vérifiez modules installés et droits. Ne cochez pas tous les métiers pour contourner un problème d’accès.

## PIL-02 — Donner un droit précis à un profil

**Pour :** Administrateur habilité

**Objectif :** Autoriser le travail demandé en conservant le périmètre approuvé.

**Avant de commencer :** La demande de droit est approuvée. Vous pouvez modifier les privilèges du profil. Mesurez l’effet sur tous les utilisateurs de ce profil.

1. Dans **Sécurité › Profils**, retrouvez le profil exact.
2. Ouvrez **••• › Privilèges**.
3. Activez le module voulu dans la colonne **Modules**.
4. Cliquez sur la fonction voulue et cochez-la dans **Fonctions**.
5. Dans **Privilèges**, cliquez sur la commande à autoriser, par exemple **Créer** ou **Valider**.
6. Vérifiez les autres droits avant de cliquer sur **Enregistrer**.
7. Sur un utilisateur du profil, ouvrez **Voir les droits effectifs** pour vérifier le résultat.


**Résultat :** Le droit ne s’applique que si module et fonction sont également activés. Les agences et ressources restent à attribuer séparément.

**En cas de problème :** Un bouton de privilège inactif indique souvent un module ou une fonction non cochés. Évitez **Tout** pour un besoin limité : il accorde davantage que la commande demandée.

## PIL-03 — Créer le compte d’un nouvel employé et lui donner son rôle

**Pour :** Administrateur habilité

**Objectif :** Permettre à une personne de travailler avec son identité et ses agences.

**Avant de commencer :** Le profil [PIL-01](#pil-01-prparer-les-rles-dune-nouvelle-quipe) existe. Les agences sont actives. Pour le libre-service RH, le matricule et l’e-mail doivent correspondre au dossier salarié.

1. Ouvrez **Sécurité › Utilisateurs** et recherchez le nom pour éviter un doublon.
2. Cliquez sur **Nouveau**.
3. Dans **Identité**, choisissez **Civilité**, puis saisissez **Nom** et **Prénom**.
4. Dans **Matricule**, reprenez celui du dossier RH s’il existe ; ne conservez pas un matricule automatique différent pour ce rapprochement.
5. Cliquez sur **Suivant** pour ouvrir **Contacts**.
6. Saisissez **E-mail professionnel** réel et vérifié, puis le téléphone professionnel si disponible.
7. Cliquez sur **Suivant** pour ouvrir **Accès**.
8. Saisissez **Identifiant de connexion** ; exemple : a.nana.
9. Laissez **Super administrateur** désactivé pour un salarié ordinaire.
10. Choisissez les **Profils** correspondant au métier.
11. Choisissez **Agence principale** et **Agences autorisées**.
12. Laissez **Mot de passe** vide pour un lien d’activation si l’e-mail fonctionne, ou définissez un mot de passe individuel transmis séparément.
13. Cliquez sur **Créer**, puis vérifiez **Voir les droits effectifs** sur ce compte.


**Résultat :** Le compte existe avec profils et agences. L’utilisateur doit réaliser sa première connexion ; une caisse ou un journal nécessitent encore leurs attributions propres.

**En cas de problème :** E-mail/identifiant déjà utilisé : retrouvez le compte existant. Libre-service absent : vérifiez matricule, e-mail et contrat actif, sans inventer un second salarié.

## PIL-HTML — Choisir le contenu et la mise en page d’un document HTML

**Pour :** Administrateur habilité

**Objectif :** Décider des propriétés imprimées et de leur présentation ; exemple : billet avec nom et siège.

**Avant de commencer :** Vous pouvez créer/modifier les modèles. Choisissez un type de document pris en charge et préparez la présentation attendue.

1. Ouvrez **Configuration › Mise en page HTML**.
2. Repérez la carte du type, par exemple **Billet voyageur**.
3. Cliquez sur **Créer le modèle HTML**, ou **Éditer HTML** si un modèle existe.
4. Dans **HTML et CSS du document**, écrivez une structure HTML simple ; utilisez des titres, paragraphes ou un tableau selon votre besoin.
5. Placez le curseur à l’endroit voulu, puis cliquez sur une propriété de **Propriétés disponibles** pour insérer son expression exacte.
6. Supprimez les expressions des informations que vous ne voulez pas afficher.
7. Supprimez **{{ contenu }}** si vous remplacez entièrement le corps standard ; sinon ce corps peut être réinséré.
8. Utilisez du CSS dans une balise style pour régler police, marges internes, colonnes et bordures.
9. Contrôlez **Aperçu** et corrigez les erreurs signalées.
10. Cliquez sur **Enregistrer**.
11. Ouvrez un vrai document du même type et vérifiez le rendu papier/PDF avec ses vraies données.


**Résultat :** Une nouvelle version du modèle contrôle contenu et présentation. Les données d’aperçu sont illustratives ; le vrai document utilise les données du dossier.

**En cas de problème :** Variable vide : vérifiez le type de document et sa propriété disponible. Les champs d’une facture ne sont pas automatiquement utilisables dans un billet. Scripts et ressources externes sont bloqués.

## PIL-COPY-one — Copier une propriété de document

**Pour :** Administrateur habilité

**Objectif :** Copier les expressions exactes sans devoir les retaper.

**Avant de commencer :** L’éditeur du bon type de document est ouvert et les propriétés sont visibles.

1. Ouvrez l’éditeur HTML du type de document avec [PIL-HTML](#pil-html-choisir-le-contenu-et-la-mise-en-page-dun-document-html).
2. Repérez la propriété voulue et cliquez sur son icône de copie à droite, pas sur son nom.
3. Collez le texte à l’emplacement voulu et conservez la syntaxe des expressions et boucles.


**Résultat :** Les expressions choisies sont dans le presse-papiers. Cliquer sur un nom de propriété l’insère dans le code ; l’icône copie seulement.

**En cas de problème :** Copie automatique refusée : ouvrez **Liste à copier**, sélectionnez le texte puis utilisez Ctrl+C ou ⌘C. Pour tout copier, sélectionnez toute cette liste.

## PIL-COPY-selected — Copier plusieurs propriétés choisies

**Pour :** Administrateur habilité

**Objectif :** Copier les expressions exactes sans devoir les retaper.

**Avant de commencer :** L’éditeur du bon type de document est ouvert et les propriétés sont visibles.

1. Ouvrez l’éditeur HTML du type de document avec [PIL-HTML](#pil-html-choisir-le-contenu-et-la-mise-en-page-dun-document-html).
2. Cochez les cases de deux propriétés voulues dans les groupes.
3. Cliquez sur **Copier la sélection (2)**. Le nombre entre parenthèses suit votre sélection.
4. Collez le texte à l’emplacement voulu et conservez la syntaxe des expressions et boucles.


**Résultat :** Les expressions choisies sont dans le presse-papiers. Cliquer sur un nom de propriété l’insère dans le code ; l’icône copie seulement.

**En cas de problème :** Copie automatique refusée : ouvrez **Liste à copier**, sélectionnez le texte puis utilisez Ctrl+C ou ⌘C. Pour tout copier, sélectionnez toute cette liste.

## PIL-COPY-all — Copier toute la liste des propriétés

**Pour :** Administrateur habilité

**Objectif :** Copier les expressions exactes sans devoir les retaper.

**Avant de commencer :** L’éditeur du bon type de document est ouvert et les propriétés sont visibles.

1. Ouvrez l’éditeur HTML du type de document avec [PIL-HTML](#pil-html-choisir-le-contenu-et-la-mise-en-page-dun-document-html).
2. Cliquez sur **Copier toutes les variables**. Les groupes repliés sont inclus.
3. Collez le texte à l’emplacement voulu et conservez la syntaxe des expressions et boucles.


**Résultat :** Les expressions choisies sont dans le presse-papiers. Cliquer sur un nom de propriété l’insère dans le code ; l’icône copie seulement.

**En cas de problème :** Copie automatique refusée : ouvrez **Liste à copier**, sélectionnez le texte puis utilisez Ctrl+C ou ⌘C. Pour tout copier, sélectionnez toute cette liste.

## PIL-HTML-RESTORE — Revenir à une version de présentation enregistrée

**Pour :** Administrateur habilité

**Objectif :** Récupérer un rendu antérieur en gardant une trace de restauration.

**Avant de commencer :** Le modèle possède plusieurs versions et vous pouvez le modifier. Choisissez la version approuvée.

1. Ouvrez l’éditeur avec [PIL-HTML](#pil-html-choisir-le-contenu-et-la-mise-en-page-dun-document-html).
2. Cliquez sur **Versions**.
3. Choisissez le numéro et la date de la version à reprendre.
4. Cliquez sur **Restaurer** dans la confirmation.
5. Vérifiez l’aperçu puis un document réel.


**Résultat :** La restauration crée une nouvelle version à partir de l’ancienne.

**En cas de problème :** **Restaurer la version enregistrée** annule seulement les modifications non enregistrées de l’éditeur : ce bouton n’est pas l’historique des versions.

## PIL-BACKUP — Créer une sauvegarde et vérifier sa fin

**Pour :** Administrateur habilité

**Objectif :** Obtenir une archive terminée pour le module et le type voulus.

**Avant de commencer :** Vous pouvez créer les sauvegardes. Le stockage et l’exécuteur des tâches de fond sont disponibles.

1. Ouvrez **Sécurité › Sauvegardes**.
2. Cliquez sur **Nouvelle sauvegarde**.
3. Choisissez **Module**.
4. Choisissez **Type : Données** ou **Fichiers** selon le besoin.
5. Cliquez sur **Créer**.
6. Ouvrez **Tâches en arrière-plan** et suivez la demande.
7. Attendez **Terminée** ; une demande en attente n’est pas une sauvegarde réussie.
8. Revenez à Sauvegardes pour vérifier type, date, version et taille.
9. Utilisez **Télécharger** sur l’archive terminée si votre procédure l’exige.


**Résultat :** Une archive Terminée peut être téléchargée. La restauration doit être testée séparément dans un environnement prévu.

**En cas de problème :** En attente persistante : faites vérifier l’exécuteur. Échouée : ouvrez le détail, relevez le message et vérifiez l’espace avant de relancer une tâche identifiée.

## PIL-RESTORE — Restaurer une sauvegarde approuvée

**Pour :** Administrateur habilité

**Objectif :** Revenir aux données d’une archive après une décision explicite de reprise.

**Avant de commencer :** Le responsable a approuvé la reprise et son périmètre. L’archive est Terminée, la version est compatible et les utilisateurs sont prévenus de l’indisponibilité.

1. Ouvrez **Sécurité › Sauvegardes**.
2. Vérifiez module, date, type et version de l’archive choisie.
3. Ouvrez **Actions › Restaurer**.
4. Lisez l’avertissement de remplacement et la création de sauvegarde de sécurité.
5. Saisissez le nom public exact du module affiché, par exemple **Equilibra · Comptabilité**.
6. Cliquez sur **Restaurer**.
7. Attendez le résultat puis contrôlez les données et références attendues avec le responsable métier.


**Résultat :** La restauration est tracée. Vérifiez le fonctionnement des postes avant reprise du travail ; télécharger une archive ne prouve pas une restauration.

**En cas de problème :** Nom refusé : recopiez le nom public affiché dans votre langue. Version incompatible ou archive invalide : arrêtez la reprise et faites examiner l’archive ; ne choisissez pas une autre archive au hasard.

## PIL-PRINTER — Affecter une imprimante aux documents d’un poste

**Pour :** Administrateur habilité

**Objectif :** Faire imprimer billets et documents sur le périphérique prévu de ce navigateur.

**Avant de commencer :** Le service informatique a installé l’agent local et fourni son adresse/code de jumelage. Une imprimante physique est disponible.

1. Sur le poste concerné, ouvrez **Imprimantes de ce poste**.
2. Dans **Agent local**, saisissez l’adresse fournie.
3. Saisissez **Code de jumelage**.
4. Cliquez sur **Tester / rafraîchir les imprimantes**.
5. Dans **Affectation des documents**, choisissez l’imprimante de chaque type utile.
6. Ouvrez un document réel de ce type et lancez son bouton **Imprimer**.
7. Vérifiez papier, marges, lisibilité et absence de coupure.


**Résultat :** Les choix sont conservés dans ce navigateur. Sans agent/imprimante sélectionnée, la boîte d’impression du navigateur peut s’ouvrir.

**En cas de problème :** Agent non connecté : vérifiez adresse, service local et jumelage avec IT. Après un envoi incertain, vérifiez file d’impression et papier avant de réimprimer.

## PIL-CSV — Importer un fichier de données avec une routine

**Pour :** Administrateur habilité

**Objectif :** Charger des lignes contrôlées sans ressaisie.

**Avant de commencer :** La routine existe et vise une table déployée. Vous pouvez importer ses données. Préparez le fichier source et vérifiez les doublons attendus.

1. Ouvrez **Sécurité › Import / Export**.
2. Sur la routine voulue, ouvrez **Télécharger le modèle CSV**.
3. Complétez les colonnes du modèle dans un fichier CSV ou XLSX, sans changer les en-têtes attendus.
4. Revenez à la routine et ouvrez **Importer un fichier**.
5. Choisissez le fichier, puis cliquez sur **Continuer**.
6. Dans **Contrôle**, examinez lignes valides, erreurs et avertissements.
7. Corrigez le fichier et recommencez le contrôle tant qu’il est refusé.
8. Choisissez **Mode d’import** selon le traitement approuvé des doublons.
9. Cliquez sur **Importer**.
10. Téléchargez le rapport et vérifiez les fiches créées avant **Terminer**.


**Résultat :** Le résultat distingue lignes importées et rejetées ; le rapport permet de retrouver les erreurs.

**En cas de problème :** Une table non déployée permet le contrôle mais bloque l’import. Ne changez pas de table cible pour contourner ce blocage.

## PIL-EXPORT — Exporter les données d’une routine

**Pour :** Administrateur habilité

**Objectif :** Produire un fichier des données autorisées par la routine.

**Avant de commencer :** La routine et sa cible existent ; vous pouvez exporter et protéger le fichier obtenu.

1. Ouvrez **Sécurité › Import / Export**.
2. Vérifiez le module, la table cible et les colonnes de la routine.
3. Ouvrez son menu **••• › Exporter**.
4. Enregistrez le fichier dans l’emplacement autorisé.
5. Ouvrez-le pour contrôler en-têtes et quelques références connues.


**Résultat :** Un fichier d’export existe ; ce fichier n’est pas une sauvegarde complète restaurable.

**En cas de problème :** Si rien ne se télécharge, vérifiez le gestionnaire de téléchargements et le droit d’export avant de relancer.

## PIL-IMPORT-BACKUP — Importer une archive de sauvegarde reçue

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une archive recevable avant une éventuelle restauration.

**Avant de commencer :** L’origine, le module et l’archive ont été vérifiés. Vous pouvez importer les sauvegardes. Importer ne vaut pas restaurer.

1. Ouvrez **Sécurité › Sauvegardes**.
2. Cliquez sur **Importer**.
3. Choisissez l’archive de sauvegarde fournie.
4. Cliquez sur **Importer** dans le formulaire.
5. Vérifiez module, version, date et statut de l’archive ajoutée.
6. Utilisez [PIL-RESTORE](#pil-restore-restaurer-une-sauvegarde-approuve) seulement si la reprise est approuvée.


**Résultat :** L’archive est référencée ; les données de travail ne sont pas remplacées par son simple import.

**En cas de problème :** Archive invalide : conservez le message et demandez une copie vérifiée. Ne renommez pas un CSV en archive de sauvegarde.

## PIL-A01 — Fermer l'agence : Agences

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Fermer l'agence » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Active. Effet annoncé : Les utilisateurs rattachés ne pourront plus y travailler.

1. Ouvrez **Configuration › Agences**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Fermer l'agence**.
6. Lisez la confirmation, puis confirmez avec **Fermer l'agence**.
7. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A02 — Rouvrir : Agences

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Rouvrir » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Inactive.

1. Ouvrez **Configuration › Agences**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Rouvrir**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A03 — Désactiver : Profils

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Désactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Actif. Effet annoncé : Les utilisateurs perdent immédiatement les droits de ce profil.

1. Ouvrez **Sécurité › Profils**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Désactiver**.
6. Lisez la confirmation, puis confirmez avec **Désactiver**.
7. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A04 — Réactiver : Profils

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Réactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Inactif.

1. Ouvrez **Sécurité › Profils**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Réactiver**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A05 — Verrouiller le compte : Utilisateurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Verrouiller le compte » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Actif.

1. Ouvrez **Sécurité › Utilisateurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Verrouiller le compte**.
6. Dans **Motif du verrouillage**, saisissez l'information exacte demandée, en décrivant les faits et leur référence vérifiable.
7. Lisez la confirmation, puis confirmez avec **Verrouiller le compte**.
8. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A06 — Déverrouiller : Utilisateurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Déverrouiller » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Verrouillé.

1. Ouvrez **Sécurité › Utilisateurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Déverrouiller**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A07 — Désactiver : Utilisateurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Désactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Actif, Verrouillé. Effet annoncé : L'utilisateur ne pourra plus se connecter. Ses sessions ouvertes sont fermées.

1. Ouvrez **Sécurité › Utilisateurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Désactiver**.
6. Lisez la confirmation, puis confirmez avec **Désactiver**.
7. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A08 — Réactiver : Utilisateurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Réactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Inactif.

1. Ouvrez **Sécurité › Utilisateurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Réactiver**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A09 — Réinitialiser le mot de passe : Utilisateurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Réinitialiser le mot de passe » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Effet annoncé : Un lien de réinitialisation valable 24 h sera envoyé. Les sessions ouvertes seront fermées.

1. Ouvrez **Sécurité › Utilisateurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Réinitialiser le mot de passe**.
6. Lisez la confirmation, puis confirmez avec **Réinitialiser le mot de passe**.
7. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A10 — Tester la connexion : Serveurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Tester la connexion » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action.

1. Ouvrez **Client de messagerie › Serveurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Tester la connexion**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A11 — Désactiver : Comptes e-mail

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Désactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : ACTIVE.

1. Ouvrez **Client de messagerie › Comptes e-mail**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Désactiver**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A12 — Activer : Comptes e-mail

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Activer » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : INACTIVE.

1. Ouvrez **Client de messagerie › Comptes e-mail**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Activer**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A13 — Tester le compte : Comptes e-mail

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Tester le compte » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action.

1. Ouvrez **Client de messagerie › Comptes e-mail**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Tester le compte**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A14 — Désactiver : Déclencheurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Désactiver » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Actif.

1. Ouvrez **Surveillance › Déclencheurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Désactiver**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

## PIL-A15 — Activer : Déclencheurs

**Pour :** Administrateur habilité

**Objectif :** Appliquer la décision « Activer » à la bonne fiche et en contrôler la trace.

**Avant de commencer :** La décision a été approuvée et votre profil autorise cette action. Statut de départ autorisé : Inactif.

1. Ouvrez **Surveillance › Déclencheurs**.
2. Recherchez la référence exacte de l'élément concerné.
3. Ouvrez son **Détail** et vérifiez son identité, son agence et son statut.
4. Ouvrez **Actions**.
5. Cliquez sur **Activer**.
6. Rouvrez le détail pour vérifier le nouvel état et la dernière ligne de l'**Historique**.


**Résultat :** L'action est enregistrée dans l'historique et le détail est actualisé. Vérifiez séparément les effets dans les documents liés, la paie ou la trésorerie avant de poursuivre le travail suivant.

**En cas de problème :** Action absente : contrôlez les états de départ ci-dessus et les droits. Si une dépendance, une période clôturée ou un règlement bloque l'opération, relevez la référence et le message exact ; ne supprimez pas les éléments liés pour contourner le contrôle. Après une erreur technique, recherchez d'abord la trace de l'action.

# Préparer les données nécessaires

## PIL-S01 — Régler : Paramétrage de l'entreprise

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. Imprimé dans les en-têtes et pieds de page de tous les documents.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configuration › Paramétrage** dans le module.
2. Cliquez sur la section **Paramétrage de l'entreprise**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Nom de l'entreprise** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Sigle** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Raison sociale** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Activité** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Capital (XAF)** | Saisissez le nombre approuvé. Minimum : 0. |
| **Registre de commerce** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Numéro de contribuable (NIU)** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Devise locale** * | Choisissez : XAF. |
| **Slogan** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Forme juridique** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Numéro CNPS** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Numéro TVA** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Logo** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## PIL-S02 — Régler : Coordonnées

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. 

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configuration › Paramétrage** dans le module.
2. Cliquez sur la section **Coordonnées**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Téléphone** | Saisissez 8 à 15 chiffres ; exemple : 699000001. |
| **Fax** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **E-mail** | Saisissez l'adresse professionnelle utilisée ; exemple : aline.nana@amour-mezam.example. |
| **Site web** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Boîte postale** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Code postal** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Adresse** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Ville** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Pays** * | Choisissez : Cameroun, Tchad, RCA, Gabon, Congo, Guinée équatoriale, Nigeria, France. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## PIL-S03 — Régler : Sécurité des sessions

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. Remplace le compte à rebours « Verrouiller l'écran » codé en dur.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configuration › Paramétrage** dans le module.
2. Cliquez sur la section **Sécurité des sessions**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Verrouillage après inactivité (min)** * | Saisissez le nombre approuvé. Minimum : 0. |
| **Longueur minimale du mot de passe** * | Saisissez un mot de passe individuel conforme à la politique ; ne réutilisez pas un mot de passe partagé. |
| **Expiration du mot de passe (jours)** * | Saisissez un mot de passe individuel conforme à la politique ; ne réutilisez pas un mot de passe partagé. |
| **Échecs avant verrouillage du compte** * | Saisissez le nombre approuvé. Minimum : 0. |
| **Sessions simultanées par utilisateur** * | Saisissez le nombre approuvé. Minimum : 0. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## PIL-S04 — Régler : Régionalisation

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. 

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configuration › Paramétrage** dans le module.
2. Cliquez sur la section **Régionalisation**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Langue des documents imprimés** * | Choisissez : Français, English. Factures, bulletins, reçus, tickets et états imprimés sont édités dans cette langue, quelle que soit la langue d'interface de l'utilisateur. |
| **Fuseau horaire** * | Choisissez : Africa/Douala (UTC+1), Africa/Lagos (UTC+1), Africa/Ndjamena (UTC+1), Africa/Abidjan (UTC+0), Europe/Paris. |
| **Format de date** * | Choisissez : JJ/MM/AAAA, AAAA-MM-JJ. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## PIL-S05 — Régler : Serveur de réplication

**Pour :** Responsable habilité du module

**Objectif :** Appliquer les réglages approuvés de cette section. Identifie ce site auprès du serveur central. Les échanges se pilotent dans Surveillance › Réplication.

**Avant de commencer :** Vous pouvez modifier le paramétrage du module. Préparez les valeurs approuvées et notez les valeurs actuelles ; ne modifiez que la section voulue.

1. Ouvrez **Configuration › Paramétrage** dans le module.
2. Cliquez sur la section **Serveur de réplication**.
3. Renseignez les champs du tableau ci-dessous avec les valeurs approuvées. Conservez les autres réglages.
4. Pour un format de numéro, vérifiez l’exemple proposé et conservez le compteur au moins au plus grand numéro déjà utilisé.
5. Cliquez sur **Enregistrer** en haut de page.
6. Rechargez puis rouvrez la même section et relisez les valeurs conservées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Nom du serveur** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Adresse** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Identifiant du site** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Jeton de synchronisation** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Chiffré ; laissé vide = inchangé. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** Les valeurs sont conservées pour les opérations futures. Un réglage ne réécrit pas automatiquement les documents déjà produits.

**En cas de problème :** Enregistrer grisé : aucun changement, accès en lecture seule ou champ invalide. Corrigez le message affiché. Un format transport/comptable exige %n ; un matricule RH exige un bloc {0000}. N’abaissez pas un compteur pour réutiliser des numéros.

## PIL-PAPER — Choisir le format papier d’un document

**Pour :** Administrateur habilité

**Objectif :** Adapter un billet, reçu ou rapport au papier réellement utilisé.

**Avant de commencer :** Vous pouvez modifier la configuration des documents. Relevez les dimensions acceptées par l’imprimante et conservez les anciens réglages.

1. Ouvrez **Configuration › Configuration des documents**.
2. Allez à **Formats papier**.
3. Sur la ligne du document voulu, saisissez **Largeur (mm)**. Pour un rouleau de 80 mm, saisissez 80.
4. Saisissez **Hauteur (mm)** ; 0 indique un rouleau thermique. Pour une feuille A4 portrait, les dimensions sont 210 par 297 mm.
5. Cliquez sur **Enregistrer**.
6. Rouvrez la page pour vérifier les dimensions conservées.
7. Ouvrez un exemplaire existant du document et contrôlez son aperçu/PDF.
8. Sur le poste d’impression, suivez [PIL-PRINTER](#pil-printer-affecter-une-imprimante-aux-documents-dun-poste) pour choisir l’imprimante, puis contrôlez un exemplaire physique.


**Résultat :** La taille est enregistrée pour ce type de document. La disposition des propriétés se règle séparément dans la mise en page HTML.

**En cas de problème :** Texte coupé : comparez taille papier, marge du modèle et réglages du pilote. Ne modifiez pas les montants pour faire tenir le document. Un PDF correct ne garantit pas le réglage d’une imprimante physique.

## PIL-R01 — Ajouter : Devises

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Devises utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Devises. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configuration › Devises**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Nom de la devise** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Symbole / code ISO** * | Utilisez un code unique conforme à votre numérotation ; recherchez d'abord un doublon. |
| **Taux de change** | Saisissez le nombre approuvé (XAF). Minimum : 0. Valeur d'une unité en devise locale. Visible lorsque Devise locale = . |
| **Devise locale** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R02 — Ajouter : Agences

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Agences utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Agences. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configuration › Agences**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Sigle de l'agence** * | Utilisez un code unique conforme à votre numérotation ; recherchez d'abord un doublon. |
| **Nom de l'agence** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Pays** * | Choisissez : Cameroun, Tchad, RCA, Gabon, Congo, Guinée équatoriale, Nigeria, France. |
| **Ville** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Téléphone** | Saisissez 8 à 15 chiffres ; exemple : 699000001. |
| **E-mail** | Saisissez l'adresse professionnelle utilisée ; exemple : aline.nana@amour-mezam.example. |
| **Adresse** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R03 — Ajouter : Modèles de documents

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Modèles de documents utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Modèles de documents. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Configuration › Modèles de documents**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape **Document** à l'aide du tableau de saisie ci-dessous.
5. Cliquez sur **Suivant**.
6. Renseignez les champs de l'étape **Mise en page** à l'aide du tableau de saisie ci-dessous.
7. Cliquez sur **Suivant**.
8. Renseignez les champs de l'étape **Accès** à l'aide du tableau de saisie ci-dessous.
9. Cliquez une seule fois sur **Créer**.
10. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Agence** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Module** * | Choisissez : Equilibra · Comptabilité, Pilotis · Administration, Transvia · Transport, Mercantis · Commerce & Stock, Talencia · RH & Paie. |
| **Type de document** * | Choisissez : ENTETE, PIED, HTML_USER_RIGHTS. |
| **Libellé** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Créer à partir de** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **En-tête de page** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Pied de page** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Paramètres (clé=valeur;…)** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. orientation, marges, police, copies… |
| **Largeur** * | Saisissez le nombre approuvé (px). Valeur proposée : 750. Minimum : 0. |
| **Longueur** * | Saisissez le nombre approuvé (px). Valeur proposée : 1060. Minimum : 0. |
| **Utilisateurs autorisés (vide = tous)** | Sélectionnez l'élément existant correspondant à votre pièce ; plusieurs choix sont possibles. |
| **Is active** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R04 — Ajouter : Profils

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Profils utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Profils. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Sécurité › Profils**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Nom du profil** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Statut** * | Choisissez : Actif, Inactif. |
| **Description** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R05 — Ajouter : Import / Export

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Import / Export utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Import / Export. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Sécurité › Import / Export**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape **Routine** à l'aide du tableau de saisie ci-dessous.
5. Cliquez sur **Suivant**.
6. Renseignez les champs de l'étape **Correspondance** à l'aide du tableau de saisie ci-dessous.
7. Cliquez une seule fois sur **Créer**.
8. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Module** * | Choisissez : Equilibra · Comptabilité, Pilotis · Administration, Transvia · Transport, Mercantis · Commerce & Stock, Talencia · RH & Paie. |
| **Libellé** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Table principale** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Tables parents** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Séparées par des virgules ; résolution des clés par code naturel |
| **Tables enfants** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **En-têtes du fichier (ordre des colonnes)** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Correspondance colonne → champ** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Valeurs par défaut (table.champ=valeur,…)** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Constantes, now(), current_user, current_branch |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R06 — Ajouter : Serveurs

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Serveurs utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Serveurs. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Client de messagerie › Serveurs**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape **Réception** à l'aide du tableau de saisie ci-dessous.
5. Cliquez sur **Suivant**.
6. Renseignez les champs de l'étape **Envoi** à l'aide du tableau de saisie ci-dessous.
7. Cliquez une seule fois sur **Créer**.
8. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Désignation** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Protocole** * | Choisissez : IMAP, POP. |
| **Serveur** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. |
| **Port** * | Saisissez le nombre approuvé. Valeur proposée : 993. Minimum : 0. IMAP 993 / 143 · POP 995 / 110 |
| **Certificat** * | Choisissez : Certificat valide, Certificat non validé, Aucun certificat. |
| **Type de serveur** * | Choisissez : Serveur SMTP, Fonction mail, Sendmail. |
| **Serveur** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Visible lorsque Type de serveur = Serveur SMTP. |
| **Port** | Saisissez le nombre approuvé. Valeur proposée : 465. Minimum : 0. 465 (SSL) · 587 (STARTTLS) · 25 Visible lorsque Type de serveur = Serveur SMTP. |
| **Connexion sécurisée** * | Choisissez : Activée, Désactivée. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R07 — Ajouter : Comptes e-mail

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Comptes e-mail utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Comptes e-mail. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Client de messagerie › Comptes e-mail**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Utilisateur** | Sélectionnez l'élément existant correspondant à votre pièce. |
| **Serveur** * | Sélectionnez l'élément existant correspondant à votre pièce. |
| **E-mail** * | Saisissez l'adresse professionnelle utilisée ; exemple : aline.nana@amour-mezam.example. |
| **Identifiant** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Par défaut : l'e-mail. |
| **Mot de passe** | Saisissez un mot de passe individuel conforme à la politique ; ne réutilisez pas un mot de passe partagé. Chiffré ; laissé vide = inchangé. |
| **Compte système (envois automatiques)** | Activez seulement si cette règle s'applique ; laissez désactivé sinon. |

\* = requis à la création. Un champ conditionnel peut devenir requis après votre choix. Si un renseignement facultatif ne s'applique pas, laissez-le vide ; les valeurs proposées doivent être vérifiées.


**Résultat :** La fiche est enregistrée et apparaît dans votre périmètre. Sa création n'exécute pas automatiquement les actions de validation ou de paiement décrites sur d'autres fiches de tâche.

**En cas de problème :** Un champ signalé doit être corrigé avant de réessayer. Une valeur déjà utilisée peut désigner une fiche existante. Pour une liste vide ou un accès refusé, vérifiez l'agence et demandez les droits nécessaires ; n'utilisez pas le compte d'un collègue.

## PIL-R08 — Ajouter : Déclencheurs

**Pour :** Administrateur habilité

**Objectif :** Enregistrer une nouvelle fiche de Déclencheurs utilisable dans vos opérations.

**Avant de commencer :** Votre profil permet de consulter et créer Déclencheurs. Préparez la fiche approuvée et les éléments à sélectionner ; une liste vide peut exiger la création préalable d'une référence.

1. Ouvrez **Surveillance › Déclencheurs**.
2. Recherchez le nom ou le code pour vérifier que la fiche n'existe pas.
3. Cliquez sur **Nouveau**.
4. Renseignez les champs de l'étape à l'aide du tableau de saisie ci-dessous.
5. Cliquez une seule fois sur **Créer**.
6. Retrouvez la fiche dans la liste et ouvrez son **Détail** pour relire les valeurs enregistrées.

### Tableau de saisie

| Champ | Saisie et contrôle |
|---|---|
| **Module** * | Choisissez : Equilibra · Comptabilité, Pilotis · Administration, Transvia · Transport, Mercantis · Commerce & Stock, Talencia · RH & Paie. |
| **Action (écran / contrôleur)** * | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. ex. salaires, payments, colis |
| **Fonctions tracées** * | Choisissez : create, edit, delete, valid, invalid, lock, unlock, attrib, simulation, open, close, update, deliver, cancel, login, restore, suspend, stop. |
| **Libellé** * | Saisissez la désignation de la pièce ou décision approuvée ; elle doit distinguer cet élément des autres. |
| **Statut** * | Choisissez : Actif, Inactif. |
| **Réplication** * | Choisissez : Non, Envoi, Réception, Envoi/Réception. |
| **Modèle du message** | Recopiez la valeur du justificatif ou de la fiche approuvée ; n'inventez pas une valeur manquante. Variables : {utilisateur} {fonction} {action} {id} {date} |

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

### Une modification de document HTML ne s’affiche pas
Vérifiez le type de document, la portée entreprise/agence, le modèle actif et l’aperçu. Chaque type fournit ses propres propriétés. Une variable absente de la liste de ce type ne devient pas disponible en la tapant dans le HTML. Conservez une copie du modèle avant modification.

### Sauvegarde, import et restauration
Une sauvegarde conserve un état restaurable. Importer une archive l’ajoute à la liste ; restaurer remplace les données du périmètre annoncé. Un export CSV est une extraction, pas une sauvegarde complète.

### Propriété de document
Valeur fournie au modèle lors de l’édition : numéro, nom ou montant, par exemple. Le modèle contrôle l’emplacement et l’apparence ; il ne doit pas inventer une donnée absente.
