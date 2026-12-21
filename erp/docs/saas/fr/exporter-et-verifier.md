# Exporter une entreprise et vérifier sa récupération

Version : 21 décembre 2026. Branche SaaS.

## Télécharger l'état actuel de votre entreprise

Objectif : conserver la base complète, les fichiers référencés et les données de
vérification de votre entreprise.

Avant de commencer : connectez-vous comme administrateur désigné de l'entreprise,
terminez la vérification MFA et préparez votre mot de passe actuel. Reconnectez les
agences et terminez leur synchronisation si leurs dernières opérations doivent
figurer dans l'export. Un indicateur « connecté » ne prouve pas une file vide.

1. Ouvrez **Mon compte**.
2. Cliquez sur **Exporter l’entreprise**.
3. Saisissez **Votre mot de passe**.
4. Cliquez une fois sur **Préparer l'export**.
5. Attendez le passage de **QUEUED** ou **RUNNING** à **COMPLETE**. La page se
   met à jour automatiquement.
6. Saisissez de nouveau votre mot de passe.
7. Cliquez sur **Télécharger l'export** pour conserver le fichier `.bsc`.
8. Cliquez sur **Télécharger le fichier de récupération**. Conservez ce JSON
   dans votre coffre confidentiel, séparément de l'export.
9. Demandez à votre opérateur autorisé un rapport de vérification de restauration.

Résultat : la base native, l'historique métier, l'audit et les fichiers référencés
sont conservés avec leurs sommes de contrôle. Les autres entreprises, secrets de
plateforme, mots de passe de connexion aux bases, journaux techniques et anciens
fichiers d'archives de sauvegarde ne sont pas inclus. Conservez ces anciennes
archives par votre procédure habituelle ; leurs enregistrements restent en base.

Les opérations d'agence pas encore reçues par le serveur ne sont jamais annoncées
comme présentes. Le manifeste indique les sites et le rapprochement nécessaire.

En cas de blocage du navigateur : autorisez les téléchargements de votre site,
puis utilisez de nouveau le bouton. En cas d'état **FAILED**, transmettez la
référence à l'opérateur. Un fichier référencé absent ou un secret illisible fait
échouer la capture ; ne considérez pas une capture partielle comme valide.

## Exporter comme administrateur général

1. Connectez-vous par `/platform/` et terminez la vérification MFA.
2. Ouvrez la fiche de préparation de l'entreprise concernée.
3. Cliquez sur **Exporter l’entreprise**.
4. Suivez les étapes de préparation et de téléchargement ci-dessus.

Résultat : l'audit identifie l'administrateur général réel. Il n'utilise pas
l'identité de l'administrateur de l'entreprise. Un employé, un ancien titulaire ou
un utilisateur d'assistance temporaire ne peut pas obtenir cet export.

## Vérifier sans remplacer la base en service

Avant de commencer : l'opérateur utilise la version correspondante du logiciel,
le fichier de récupération légitime et un nouveau répertoire inexistant.
Le JSON doit rester privé ; sous Unix, utilisez le mode `0600`.

1. Placez les deux fichiers dans des emplacements privés.
2. Exécutez en adaptant les chemins :

   ```text
   python manage.py saas_verify_export entreprise.bsc /recuperation/nouvelle-copie --recovery-file /coffre/entreprise-recovery.json
   ```

3. Pour PostgreSQL, fournissez aussi `--postgres-config` avec la connexion privée
   d'un serveur dédié à la vérification. La restauration crée une nouvelle base
   aléatoire avec un rôle restreint.
4. Vérifiez `verified: true` et le rapport `verification.json`.
5. Contrôlez le rapprochement des agences et conservez le rapport.
6. Gardez cette copie isolée. Son état `ISOLATED_DO_NOT_LAUNCH` interdit de la
   considérer comme une remise en service autorisée. Les sessions, accès
   d'assistance, connexions et agences exigent une procédure d'activation séparée.

Résultat : les lignes et identifiants des tables, les fichiers et leurs sommes de
contrôle correspondent à la capture. La base contient une seule entreprise et
aucune table de plateforme. Un répertoire existant est toujours refusé.

En cas d'échec : gardez la copie isolée pour le diagnostic et choisissez une
nouvelle destination pour la tentative suivante. Ne remplacez pas la base active.

## Prévoir la fenêtre de capture

Les opérations de l'entreprise peuvent attendre pendant la capture ; les autres
entreprises restent disponibles. La limite par défaut est de 512 Mio de charge
non compressée. Cette version prépare le paquet en mémoire : l'opérateur doit
vérifier la capacité avant d'augmenter `SAAS_EXPORT_MAX_BYTES`. Les maintenances
externes qui contournent l'application doivent être arrêtées pendant la capture.
