# Récupérer une fiche supprimée

Version 1 — 15 décembre 2026

## Objectif

Récupérer une fiche supprimée par erreur en conservant son identifiant et ses données restantes.

## Avant de commencer

Votre profil doit autoriser **Corbeille → Consulter** et **Corbeille → Restaurer**. Vous devez aussi disposer des droits **Consulter** et **Supprimer** de l'écran d'origine. Un administrateur habilité accorde ces droits depuis **Sécurité → Profils → Éditer les privilèges**. Les profils ordinaires ne reçoivent aucun nouveau droit automatiquement.

La société et les modules concernés doivent être actifs. Vos restrictions d'agence, de gestionnaire et de confidentialité restent applicables.

## Restaurer une fiche

Exemple : vous avez supprimé par erreur la devise **Dollar US (USD)**.

1. Ouvrez **Pilotis → Sécurité → Corbeille**.
2. Dans **Type de fiche**, choisissez **Pilotis · Administration · Configuration · Devises**.
3. Saisissez **USD** dans **Rechercher**, puis cliquez sur **Afficher**.
4. Retrouvez la fiche et vérifiez la date de suppression.
5. Cliquez sur **Examiner**.
6. Vérifiez son nom, son identifiant et les éventuels blocages.
7. Saisissez un **Motif de restauration**, par exemple **Suppression accidentelle pendant la mise à jour du taux USD**.
8. Cliquez sur **Restaurer**.
9. Ouvrez la liste **Devises** pour vérifier la fiche récupérée.

**Résultat :** la fiche quitte la corbeille et revient dans sa liste d'origine. L'historique conserve l'auteur et le motif de la restauration. Si la synchronisation est activée, le changement suit le circuit habituel.

La restauration ne relance aucun paiement, mouvement de stock, livraison ou calcul de paie. Les fiches liées se récupèrent séparément.

## Restaurer un compte ou un profil

1. Choisissez **Utilisateurs** ou **Profils** et suivez les étapes précédentes.
2. Contrôlez les agences et profils du compte, ou les privilèges du profil récupéré.
3. Utilisez **Réactiver** après cette vérification.
4. Pour un compte, organisez la réinitialisation ou l'activation du mot de passe si nécessaire.

**Résultat :** le compte ou le profil revient **inactif**. Les nouvelles suppressions conservent les identifiants, les adresses e-mail et les affectations. Les nouveaux profils supprimés conservent leurs droits. Les anciennes sessions et les anciens liens d'activation/réinitialisation sont invalidés. Le compte récupéré doit changer de mot de passe.

La récupération d'un compte exige aussi `ADMIN.utilisateurs.edit`. Seul un super administrateur peut récupérer un compte super administrateur. La protection des opérateurs de plateforme reste appliquée.

La récupération d'un profil exige `ADMIN.profils.edit_privileges`. Un administrateur ordinaire ne peut pas récupérer des droits qu'il ne possède pas, ni le profil réservé `ADMINISTRATEUR`.

## Récupérer une attribution de paie

Choisissez **Talencia · RH & Paie · Attributions de paie**. Les droits de consultation et d'attribution des éléments de paie sont requis, en plus des droits de corbeille. Les nouvelles suppressions d'attributions conservent les fiches. Une attribution variable d'un mois clôturé reste bloquée.

Les tâches et préférences personnelles restent accessibles uniquement à leur propriétaire. Les correspondances comptables exigent les droits de consultation/modification du paramétrage comptable.

## En cas de problème

| Situation | Action |
| --- | --- |
| Fiche liée supprimée | Restaurez d'abord la fiche liée, puis rechargez la page. |
| Référence unique déjà utilisée | Faites vérifier la fiche de remplacement par le responsable. |
| Fiche modifiée entre-temps | Rechargez la page et vérifiez la version courante. |
| Droits insuffisants | Faites vérifier les droits de corbeille et ceux de l'écran d'origine. |
| Mois de paie ou exercice clôturé | Contactez le responsable paie/comptabilité et suivez la procédure habituelle. |
| Opération financière protégée | Demandez une vérification métier au responsable. |
| Module installé à récupérer | Utilisez **Sécurité → Modules** et la procédure de licence/installation. |
| Configuration gérée par le serveur maître | Effectuez la récupération sur le maître, puis synchronisez l'agence. |
| Échec de l'audit | Aucune restauration n'a eu lieu. Faites résoudre le problème avant de réessayer. |
| Identité d'un ancien compte effacée | Utilisez une sauvegarde vérifiée. |

## Limites

Seules les données conservées avec un marqueur de suppression sont récupérables ici. Les données effacées physiquement, les fichiers effacés et les enfants supprimés définitivement par un ancien traitement nécessitent une sauvegarde.

Les identifiants anonymisés des anciens comptes et les droits déjà effacés des anciens profils ne peuvent pas être reconstruits automatiquement. Vérifiez les droits restants avant de réactiver un ancien profil.

Dans Mercantis, les clients/fournisseurs archivés restent accessibles par leur filtre **Corbeille** et leur action **Restaurer** habituels. Ce statut d'archivage est distinct de la suppression logique présentée ici.

La restauration d'une sauvegarde complète reste une opération séparée. Cette corbeille ne propose ni purge définitive ni restauration en masse.
