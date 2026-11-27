# G-Booking (Transport) — choix de conception

Quand la maquette (Transport-Build-Reference), les écrans et la spécification divergeaient,
la solution retenue est celle d'un logiciel moderne, fiable et auditable.

| Sujet | Retenu | Pourquoi |
|---|---|---|
| Statuts voyage | En attente / Démarré / Arrivé / Suspendu / Annulé ; « En retard » = drapeau (`delay_minutes`) | Un retard n'est pas un état du cycle de vie : un voyage en retard reste vendable. |
| Véhicule | Facultatif à la création, obligatoire pour démarrer ; le **plan de salle** fixe le nombre de places | On planifie avant d'affecter le parc. |
| Sièges | Contrainte unique en base sur les sièges vivants + verrou de 2 min (`SeatHold`) pendant la vente | Deux guichets ne peuvent jamais vendre le même siège. |
| Aller-retour | Le billet retour est créé « ouvert » et affecté plus tard (Billets › Affecter le retour) | Le voyageur choisit sa date de retour après coup. |
| Encaissements | Registre `Payment` ; soldes de caisse/banque **calculés** depuis les écritures | Aucun solde stocké qui puisse dériver. |
| Corrections | Une écriture validée ne se modifie ni ne se supprime : on l'invalide (contre-passation) | Piste d'audit complète. |
| Fermeture de caisse | Billetage → écart passé en écriture ; au-delà de la tolérance, demande d'explication automatique ; trop de demandes en attente bloquent l'ouverture | Contrôle interne. |
| Annulation billet | Pénalité selon la grille du paramétrage (≥ 24 h, < 24 h, après départ) ; remboursement depuis la session ouverte | Règle explicite, paramétrable. |
| Contrôle avant départ | 29 points, verdict recalculé par le serveur ; les documents expirés du registre l'emportent sur la saisie | Sécurité : impossible de « cocher conforme » un véhicule non assuré. |
| SMS | Jamais d'envoi simulé : sans fournisseur, les messages restent « En file » avec le motif ; passerelle HTTP générique | Pas de faux positifs. |
| QR code | QR réel (bibliothèque `qrcode`) sur billets, étiquettes et reçus | Le motif de la maquette n'était pas lisible. |
| Numérotation | Formats à jetons `%a %n %y %Y %m`, compteur par agence et par an, « Dernier n° » en avance seulement | Reprise après incident sans doublon. |

## Automatismes

`python manage.py booking_tick --loop` (ou chaque minute via cron) : démarrage/arrivée des voyages
en mode AUTO, libération des réservations non payées avant le départ, purge des verrous de siège,
envoi des SMS en file.

## Activer le module sur une base existante

`python manage.py enable_booking` (idempotent) : catalogue des droits, module installé, droits du
profil ADMINISTRATEUR, données de référence (types d'opération système, modèles SMS, catégorie CLASS).
