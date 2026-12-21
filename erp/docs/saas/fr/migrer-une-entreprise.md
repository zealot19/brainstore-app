# Migrer une entreprise existante

Version : 21 décembre 2026.

## Préparer une copie sans modifier la source

**Objectif :** vérifier les données de l’entreprise avant toute mise en service.

**Avant de commencer :** préparez une sauvegarde native, les fichiers téléversés,
les clés légitimes de récupération et un environnement SaaS distinct. Ne lancez
jamais `saas_init` sur l’ancienne base de l’entreprise.

1. Créez un fichier privé de connexion JSON avec la clé `database` et les
   paramètres Django `ENGINE`, `NAME`, et, pour PostgreSQL, `HOST`, `PORT`, `USER`,
   `PASSWORD`. Limitez ses droits à `0600` sous Unix.
2. Lancez `python manage.py saas_inventory --source-config /prive/source.json
   --company UUID-ENTREPRISE --output /prive/inventaire.json` sur une seule ligne.
3. Vérifiez l’identité, les comptes, les effectifs, les écritures et les blocages.
4. Résolvez chaque blocage. Une référence à une autre entreprise ne donne pas le
   droit de copier ses employés ou leurs identifiants.
5. Préparez un dossier de rapport neuf avec :

   ```text
   python manage.py saas_migrate_company --source-config /prive/source.json --company UUID-ENTREPRISE --destination /prive/revue/amour-essai --source-media-root /ancienne/application/media --legacy-field-key-file /prive/coffre/cle-champs.txt
   ```

6. Comparez `migration-report.json`, les nombres de lignes, les empreintes des
   tables et fichiers, les comptes et les totaux financiers.
7. Conservez le rapport, la nouvelle base, ses clés et son manifeste privé.

**Résultat :** une copie isolée avec l’état `VERIFIED_AWAITING_APPROVAL`. Aucune
adresse publique n’est créée. Les UUID, relations, écritures validées, références
de paiement, brouillons et changements en attente sont rapprochés. La source
reste en lecture seule. Une nouvelle exécution identique vérifie la copie avant
réutilisation ; elle refuse une source ou une destination modifiée.

**En cas de problème :** gardez la source intacte. Un tableau inconnu, une colonne
sans correspondance, un changement sans entreprise ou une référence contradictoire
bloque la procédure. Fournissez la clé Fernet réellement configurée dans l’ancien
système pour les champs chiffrés ; ne créez pas une clé de remplacement.

## Choisir l’administrateur de l’entreprise

**Objectif :** conserver un seul administrateur désigné et réviser les anciens
super administrateurs sans changer leurs comptes dans la source.

1. Relevez l’UUID et `source_fingerprint` dans le rapport courant.
2. Créez un fichier privé de décisions :

   ```json
   {
     "format": "brainstore-owner-review/1",
     "company_id": "UUID-ENTREPRISE",
     "source_fingerprint": "EMPREINTE-EXACTE",
     "owner_id": "UUID-ADMINISTRATEUR-ACTIF",
     "accounts": {
       "UUID-AUTRE-ANCIEN-SUPER-ADMIN": {
         "status": "INACTIVE",
         "profiles": []
       }
     }
   }
   ```

3. Incluez chaque autre ancien super administrateur, même inactif. Tout profil
   accordé doit appartenir à cette entreprise.
4. Ajoutez `--owner-review-file /prive/decisions.json` à la préparation d’une
   nouvelle copie, puis à son activation.
5. Vérifiez `reviewed_accounts` et les effectifs de la copie.

**Résultat :** seul l’administrateur choisi conserve le pouvoir de gestion de
l’entreprise. Les autres comptes reçoivent exactement le statut et les profils
révisés. Les mots de passe et droits de la source ne changent pas.

**En cas de problème :** une décision incomplète, un profil étranger ou une
empreinte périmée est refusé. Refaites la revue sur le nouvel inventaire.

## Approuver la mise en service

**Objectif :** ouvrir l’adresse `/amour-mezam/` après une revue complète.

**Avant de commencer :** obtenez la fenêtre de maintenance approuvée, le mot de
passe courant et le code MFA de l’Administrateur général. Une attestation ne
stoppe pas automatiquement l’ancienne application ou ses agences.

1. Arrêtez les écritures de l’ancienne application et de ses tâches automatiques.
   Réconciliez les opérations des agences hors ligne avant cette étape.
2. Préparez une **nouvelle copie finale** avec `saas_migrate_company` et l’option
   `--source-quiesced`. Réutilisez les mêmes décisions de rôles si nécessaires.
3. Vérifiez le rapport final, les fichiers, les totaux et l’absence de blocage.
4. Exécutez :

   ```text
   python manage.py saas_activate_migration --source-config /prive/source.json --report /prive/revue/amour-final/migration-report.json --general-username general.admin --slug amour-mezam --confirm-company-code AMOUR --reason "Mise en service approuvee" --source-media-root /ancienne/application/media --legacy-field-key-file /prive/coffre/cle-champs.txt --source-quiesced
   ```

5. Saisissez le mot de passe et le code MFA aux invites sécurisées. Pour une tâche
   automatisée, utilisez `--password-file` et `--mfa-code-file` avec des fichiers
   privés ; ne passez jamais leurs valeurs dans la ligne de commande.
6. Vérifiez `READY`, conservez `activation-receipt.json` et ouvrez **Entreprises**,
   puis **Migration**, dans la plateforme.
7. Demandez à l’administrateur désigné de se connecter à
   `/amour-mezam/connexion/` avec ses identifiants conservés et de réinscrire son
   appareil MFA si demandé.
8. Vérifiez les rôles et l’historique avant de reprendre les opérations. Conservez
   l’ancienne application arrêtée. Les anciennes connexions d’agences sont
   révoquées ; utilisez le futur parcours d’appairage avant de les réinstaller.

**Résultat :** la propriété, la fermeture des anciennes sessions et la preuve
locale d’activation sont validées avant publication de l’adresse centrale. Les
anciens pouvoirs MFA, réinitialisation et assistance ne sont pas réimportés.
Les paramètres existants sont préservés ; les licences commerciales restent
soumises à leur vérification habituelle. Une entreprise inactive reste suspendue.

**En cas de problème :** ne rendez jamais les deux copies modifiables. Après une
interruption d’accusé de réception central, relancez avec le même rapport, code,
adresse et décisions. La preuve locale permet la reprise sans répéter les
changements validés. Une reprise terminée ne ferme pas les nouvelles sessions et
ne rétablit pas un ancien administrateur. Si les données ou fichiers ont changé,
préparez une nouvelle copie. Conservez les copies en échec pour investigation.
Un retour à l’ancienne base après de nouvelles ventes nécessite une réconciliation
métier ; il n’est pas effectué automatiquement.
