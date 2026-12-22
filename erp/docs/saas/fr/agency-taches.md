# Tâches entreprise et agence — français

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

## Installer et utiliser l’agence (procédure prévue ; interface non confirmée)

Cette partie est une liste de vérification d’acceptation, pas une procédure de boutons utilisable. Revalider l’appairage, l’initialisation vide, la synchronisation automatique et Windows sur l’interface finale avant publication du guide opérateur de version. Ce document ne certifie aucun installateur ni essai Windows.

Prérequis : installateur pris en charge et testé, approbation de l’Administrateur d’entreprise pour l’agence, employés/droits/données affectés, accès internet initial et sauvegarde protégée. Préparer un seul serveur local actif par agence ; les employés utilisent son adresse LAN approuvée.

1. Faire autoriser l’entreprise et l’agence par l’Administrateur d’entreprise, qui remet l’autorisation à usage unique via l’interface livrée.
2. Installer la version prise en charge. Vérifier l’URL, l’identité de l’entreprise, l’agence et la portée du poste avant appairage.
3. Terminer le téléchargement initial autorisé et vérifier les fichiers requis. Ne pas commencer le travail sur une initialisation incomplète. Reprendre par la procédure livrée sans supprimer les données.
4. Se connecter avec un compte local affecté. Garder la même adresse locale pendant la coupure WAN ; respecter les limites d’autorité. Un paiement fournisseur reste en attente jusqu’à vérification.
5. Consulter l’état livré : données/fichiers en attente, dernier échange et conflits. Après reconnexion, rapprocher UUID sources, caisse, stock et fichiers. Une nouvelle tentative ne justifie pas de ressaisir une vente.
6. Avant mise à jour, réparation ou remplacement, vérifier une sauvegarde protégée incluant les opérations non synchronisées. Préserver les données à la désinstallation et neutraliser l’ancien serveur lors du remplacement.

Dépannage : vérifier alimentation/LAN/service si l’application locale est inaccessible ; achever l’initialisation autorisée si des données/fichiers manquent ; solliciter l’Administrateur d’entreprise pour une autorisation rejetée/révoquée ; mettre à jour par une version compatible ; faire traiter les conflits conservés. Un export cloud ne récupère pas une vente restée uniquement sur un disque local perdu.

Acceptation et preuves : [dossier QA](../qa/README.md). Parcours métier détaillés et séparation des rôles : [plan QA existant](../../qa-handoff/TEST-PLAN.md). Export, migration et assistance disposent de guides distincts.

Sources : `apps/tenancy/templates/tenancy/{companies,company_new,activate}.html` et `apps/tenancy/forms.py`, consultées le 21 décembre 2026 ; à revérifier sur le commit final intégré.
