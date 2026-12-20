# Exporter les données et contrôler une archive de sortie

Version 1 · 20 décembre 2026

Objectif : conserver les identifiants, montants, pièces jointes et liens d'audit sans recréer des ventes ou encaissements.

Préparation : compte administrateur de la société, MFA, droits **ADMIN.routines.export_data**, **ADMIN.routines.import** et **ADMIN.historique.export**. Protégez les ZIP téléchargés sur un disque chiffré : ils contiennent des données personnelles et financières en clair.

1. Ouvrez **Administration → Portabilité**.
2. Sélectionnez les modules et éventuellement une agence.
3. Cliquez sur **Exporter une page** et conservez le ZIP.
4. Lisez `next_cursor` dans `manifest.json`. S'il existe, copiez-le dans **Curseur de continuation**, gardez les mêmes modules et agence, puis exportez la page suivante. Continuez jusqu'à un curseur vide. Suspendez les écritures métier pendant l'ensemble de l'export.
5. Dans **Inspection**, sélectionnez le ZIP puis cliquez sur **Importer pour contrôle**. L'identifiant de société doit correspondre à celui de l'installation.
6. Vérifiez les nombres de fiches, événements et fichiers. Téléchargez la copie conservée pour comparer son empreinte SHA-256 avec l'original.

Résultat : une archive de contrôle chiffrée est conservée dans le répertoire privé des sauvegardes. Le même ZIP donne le même reçu. Aucune écriture opérationnelle n'est activée. Sauvegardez séparément les clés de chiffrement.

Le ZIP documenté contient des fichiers JSON/NDJSON UTF-8, les identifiants d'origine et les octets exacts des pièces jointes. Les liens entre pages peuvent être externes. Dédupliquez l'audit par site source et identifiant. Les paramètres secrets et comptes d'authentification sont exclus ; les modèles omis figurent dans le manifeste. Les empreintes détectent une corruption, sans authentifier l'auteur.

Limites : 10 000 fiches principales par page, 64 Mio compressés ou décompressés, 2 000 fichiers, 100 000 fiches/événements. Réduisez la page si nécessaire. Un audit dépassant à lui seul la limite nécessite un export préparé par l'exploitant. Ne supprimez pas d'événements pour contourner la limite.

En cas d'erreur de société, d'empreinte ou de lien de pièce jointe, l'import est rejeté. Obtenez un nouvel export. Si une pièce manque sur le serveur, restaurez-la d'abord. Si le quota est atteint, faites libérer un espace approuvé. Un curseur exige les mêmes modules et la même agence.

L'import sert au contrôle, pas à une migration opérationnelle immédiate. Un adaptateur de destination doit réunir les pages, résoudre les références, préserver les identifiants et vérifier balances, stocks, soldes et fichiers dans un environnement isolé avant toute activation approuvée. Cette archive ne remplace pas une sauvegarde complète de l'instance.
