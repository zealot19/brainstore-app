# Programmer une modification de réglementation de paie

Version 1 — 19 décembre 2026

**Objectif :** préparer une nouvelle formule, de nouveaux paramètres ou une activation future, en conservant la règle de base et les paies antérieures.

## Avant de commencer

Il vous faut **Talencia → Réglementations → Modifier**, la double authentification et une modification approuvée par votre responsable paie/finance. Les valeurs d’exemple ci-dessous sont fictives et ne constituent pas des taux légaux.

La programmation couvre les **Réglementations** de paie : formule, paramètres et activation. Les grilles salariales, barèmes, paramètres généraux et champs de TVA commerciale conservent leurs procédures actuelles.

## Programmer la nouvelle version

1. Ouvrez **Talencia → Configuration → Réglementations**.
2. Retrouvez la règle et choisissez **Actions → Programmer une version**.
3. Renseignez une **Date d'effet** future.
4. Renseignez le **Dernier jour d'effet**, ou laissez-le vide pour une modification sans fin prévue.
5. Modifiez **Paramètres** ou **Formule**, et choisissez **Réglementation active**. Exemple fictif : pour `return p.flat;`, remplacer `flat=100` par `flat=200` ne nécessite aucune modification du code de l’application.
6. Renseignez le **Motif de programmation** avec la référence de l’approbation.
7. Cliquez sur **Programmer**.
8. Vérifiez la ligne créée dans **Versions programmées** et conservez son numéro de version.

**Résultat :** la règle de base reste inchangée. La version datée conserve son auteur, sa date de création et son motif. Une modification ultérieure termine une programmation précédente sans fin au jour précédant sa nouvelle date d’effet. Les périodes bornées qui se chevauchent sont refusées.

La sélection dépend du **début réel de la période de paie**. Si vos périodes commencent le 25, une période de janvier commençant le 25 décembre utilise la version valable le 25 décembre. Aucun prorata automatique n’est calculé pour une modification en cours de période. Une date entre deux débuts de période prend effet à la première période dont le début se situe dans la plage. Après une plage temporaire, la règle de base s’applique à nouveau si aucune autre version n’est prévue.

L’action **Modifier** conserve la formule, les paramètres et l’activation des règles existantes. Utilisez **Programmer une version** pour les faire évoluer.

## Vérifier le résultat

1. Simulez une période future concernée, avec la procédure normale de paie.
2. Contrôlez les avantages et retenues avant de valider les bulletins.
3. Rapprochez la version sélectionnée et l’instantané du lot avec la modification approuvée.

**Résultat :** les nouveaux lots conservent la formule, les paramètres, l’activation, le numéro de version et les dates retenues. Les lignes de bulletin conservent la version utilisée. Les bulletins déjà validés/clôturés et les anciens instantanés ne sont pas réécrits par la programmation.

## Retirer une modification future

1. Revenez à **Programmer une version** pour la même règle.
2. Retrouvez la version future dans **Versions programmées**.
3. Renseignez le **Motif de l'annulation**.
4. Cliquez sur **Annuler la programmation**.

**Résultat :** la version et son annulation restent dans l’historique. Sa programmation précédente reprend sa durée initiale si elle avait été terminée par cette modification. Annulez d’abord les programmations ultérieures. Une version commencée ou utilisée dans une paie validée/clôturée ne peut pas être annulée par cette action.

**En cas de problème :** contrôlez les dates en cas de chevauchement. Une formule invalide ou un motif absent empêche l’enregistrement. Une indisponibilité de l’audit annule la modification de configuration.
