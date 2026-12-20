# Réconcilier un conflit de stock répliqué

Version 1 — 19 décembre 2026

**Objectif :** conserver les deux tentatives de modification et décider après contrôle, sans écraser silencieusement une quantité.

## Avant de commencer

Il vous faut un compte individuel, la double authentification, l’accès à l’agence et **Administration → Réplication → Consulter / Réconcilier les conflits**. Le nouveau droit doit être attribué aux profils concernés.

Chaque nouvelle modification de stock indique la version précédente qu’elle a modifiée. Si cette version ne correspond pas, le lot et ses mouvements associés restent en attente. Une relance identique ne crée pas de doublons. Les mouvements de stock existants ne sont pas réécrits.

## Contrôler et décider

1. Ouvrez **Pilotis → Surveillance → Réplication**.
2. Retrouvez la référence dans **Réconciliation des stocks**.
3. Cliquez sur **Télécharger les deux tentatives** et réservez cette preuve aux personnes chargées du contrôle.
4. Contrôlez le stock physique et les opérations non envoyées de l’agence. Rapprochez ventes, retours, paiements et pièces. Effectuez les annulations, remboursements ou corrections d’inventaire nécessaires par leurs procédures normales.
5. Si la décision vérifiée est de garder l’état de cette installation et de rejeter les tentatives de stock en attente, renseignez **Motif et références du rapprochement**. Mentionnez le contrôle physique et les pièces concernées.
6. Cochez **Stock physique et pièces associées rapprochés**.
7. Cliquez sur **Conserver l'état local et rejeter ces tentatives de stock**.
8. Relancez la réplication. Comparez stock, ventes et trésorerie sur les deux sites.

**Résultat :** la décision est explicite et auditée. Le conflit et les tentatives restent conservés. Les mêmes tentatives de stock rejetées ne seront pas appliquées à la relance. Les autres types d’opérations du lot suivent leur traitement normal ; cette décision ne les annule ni ne les rembourse. Rapprochez leurs conséquences avant de confirmer.

Aucune fusion ni acceptation automatique de l’état distant n’est effectuée. Si un autre résultat doit être accepté, conservez les files et les sauvegardes, puis préparez une correction supervisée. Ne videz jamais une file et ne supprimez pas les preuves pour masquer l’écart.

**En cas de problème :** l’indisponibilité de l’audit annule la décision. Une agence hors de votre périmètre est refusée. Une réception ou un amorçage ne peut pas avancer son curseur au-delà d’un conflit de stock non résolu. Les anciens changements sans version précédente peuvent nécessiter un contrôle lors de la mise à niveau.
