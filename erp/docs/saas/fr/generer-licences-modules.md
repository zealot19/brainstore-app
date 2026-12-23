# Créer une entreprise et générer ses licences de modules

Version 1 · 23 décembre 2026

## Créer l’entreprise

Objectif : préparer un espace séparé et désigner son administrateur.

Avant de commencer : connectez-vous comme **Administrateur général** sur `/platform/`. Effectuez les contrôles de sécurité demandés. Le service de préparation des entreprises doit fonctionner.

1. Cliquez sur **Créer une entreprise**.
2. Saisissez le nom, le code, l’adresse et la ville du siège. Choisissez un nom unique pour son URL.
3. Renseignez l’identifiant, l’e-mail et le nom de l’administrateur désigné.
4. Vérifiez le pays et la langue initiale. Les valeurs camerounaises comprennent XAF, +237, neuf chiffres nationaux et Africa/Douala.
5. Choisissez les modules commerciaux demandés. Administration est inclus sans licence payante.
6. Cliquez sur **Créer l’entreprise** et attendez **Prêt**. Si la préparation échoue, faites corriger la cause puis relancez la même demande.
7. Revenez à **Entreprises** et ouvrez **Agences et licences** pour cette entreprise.

Résultat : l’entreprise dispose de sa base de données. La sélection d’un module ne suffit pas à activer son accès payant. L’invitation de l’administrateur reste une étape distincte ; consultez les [tâches d’entreprise et d’agence](agency-taches.md).

## Générer une licence avec une date d’expiration

Objectif : activer un module commercial jusqu’à la date choisie.

Avant de commencer : l’entreprise doit être **Prêt**. Seul l’Administrateur général peut générer et retrouver ces codes. Une licence ouvre le module ; chaque employé doit aussi posséder les rôles et droits nécessaires.

1. Dans **Agences et licences**, repérez **Générer et retrouver les licences**.
2. Dans **Entreprise ou agence**, choisissez **Entreprise (SaaS)** pour l’accès en ligne de l’entreprise. Pour une agence précise, sélectionnez cette agence. Cliquez sur **Afficher** puis vérifiez **Destination**.
3. Choisissez **Module**, par exemple Transvia pour le transport ou Equilibra pour la comptabilité.
4. Renseignez **Date d’expiration**, par exemple le 31 décembre 2027. Choisissez aujourd’hui ou une date future.
5. Renseignez **Utilisateurs maximum** et **Agences maximum**. `0` signifie illimité. Par exemple, `25` et `2` correspondent à vingt-cinq utilisateurs et deux agences.
6. Cliquez sur **Générer et activer la licence**.
7. Vérifiez le module, l’expiration et les limites dans **Licences actuelles**.
8. Répétez pour chaque module nécessaire. Chaque module peut avoir sa propre date d’expiration.

Résultat : le code est généré, enregistré et activé pour la destination choisie. Administration affiche **Gratuit · accès permanent · aucune licence requise** et ne figure pas dans le formulaire des modules payants. Sans module commercial ayant une licence valide, l’accès commercial reste verrouillé ; Administration et la récupération autorisée restent disponibles. Une installation existante reçoit les affectations de son agence lors de la synchronisation.

En cas de problème : corrigez le champ signalé si la date ou une limite est invalide. Si l’activation est refusée, vérifiez l’entreprise, l’agence et le module sélectionnés. La licence de l’entreprise et l’affectation à une agence sont deux destinations distinctes : générer l’une n’active pas automatiquement l’autre.

## Retrouver et transmettre un code perdu

Objectif : transmettre à nouveau le même code actuel.

1. Ouvrez **Agences et licences** pour l’entreprise.
2. Sélectionnez la destination d’origine, entreprise ou agence, puis cliquez sur **Afficher**.
3. Dans **Licences actuelles**, repérez le module et cliquez sur **Copier** près de son code.
4. Pour transmettre tous les codes enregistrés, ouvrez **Copier toutes les licences pour les transmettre** puis cliquez sur **Copier toutes les licences**.
5. Collez le résultat dans votre canal privé habituel et envoyez-le au destinataire prévu. L’application n’envoie aucun message automatiquement.

Résultat : le code enregistré est copié. Si le navigateur refuse le presse-papiers, utilisez le texte sélectionné et appuyez sur Ctrl+C ou Cmd+C. Le code actuel reste accessible lors d’une prochaine visite ; ne générez pas une nouvelle licence uniquement parce que le destinataire a perdu sa copie.

## Renouveler un module

1. Sélectionnez la même destination, entreprise ou agence.
2. Choisissez le module et sa nouvelle date d’expiration ; vérifiez ses limites.
3. Cliquez sur **Générer et activer la licence**, puis copiez le nouveau code actuel.

Résultat : la licence enregistrée pour cette destination et ce module est remplacée. La page présente les licences actuelles, pas l’historique des émissions. Un code expiré reste accessible avec la mention **Expirée** ; le copier ne prolonge pas sa validité.
