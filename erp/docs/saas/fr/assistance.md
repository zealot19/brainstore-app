# Examiner une entreprise avec une assistance temporaire

Version : 21 décembre 2026. Branche SaaS.

## Ouvrir une assistance

**Objectif :** examiner un problème sans utiliser le compte d'un employé.
L'assistance fonctionne en lecture seule.

**Avant de commencer :** connectez-vous à la plateforme avec le compte
Administrateur général, terminez la vérification MFA et précisez le motif.
L'entreprise doit être prête.

1. Ouvrez la fiche de préparation de l'entreprise.
2. Cliquez sur **Ouvrir une assistance**.
3. Renseignez **Motif de l'assistance**.
4. Renseignez **Durée (minutes)** : 30 par défaut, 60 au maximum.
5. Cliquez sur **Autoriser l'assistance**.
6. Copiez le lien privé et ouvrez-le vous-même. Ne le transmettez pas à un employé.
7. Vérifiez le nom de l'entreprise. La session de cette entreprise déjà ouverte
   dans ce navigateur sera fermée.
8. Cliquez sur **Commencer l'assistance**.
9. Vérifiez le bandeau **Assistance temporaire · Lecture seule**, votre identifiant,
   le motif et l'heure de fin.

**Résultat :** une identité technique distincte ouvre les écrans autorisés par
les modules installés et leurs licences. Chaque requête est auditée dans
l'entreprise et dans la plateforme. Le lien fonctionne une seule fois.
L'identité technique n'a aucun mot de passe et n'est pas l'administrateur de
l'entreprise.

La création de comptes, les changements de droits, les modifications métier et
la création de liens de réinitialisation sont refusés. Demandez à
l'Administrateur de l'entreprise d'effectuer les changements approuvés avec son
propre compte.

## Terminer ou révoquer l'assistance

1. Cliquez sur **Terminer l'assistance** dans le bandeau, ou déconnectez-vous.
2. Pour révoquer depuis la plateforme, retournez sur **Ouvrir une assistance**.
3. Dans **Autorisations récentes**, cliquez sur **Révoquer** pour la visite voulue.

**Résultat :** la requête suivante de la visite révoquée est refusée.
L'expiration, l'entreprise, la session locale, l'habilitation de l'opérateur et
sa vérification MFA sont contrôlées à chaque requête. Une indisponibilité du
contrôle central ferme l'accès.

## Résoudre un blocage

- Lien invalide, expiré ou déjà utilisé : autorisez une nouvelle visite.
- MFA demandé : terminez la vérification sur le compte Administrateur général.
- Lecture seule : faites réaliser la modification par l'administrateur de
  l'entreprise.
- Audit indisponible : faites rétablir l'audit avant de recommencer.
- Navigateur verrouillé : déconnectez-vous, puis ouvrez une nouvelle visite
  autorisée. Aucun mot de passe technique n'est à récupérer ou à partager.
