# Brainstore Administration — Build reference

Proposition de refonte du module **Administration** (BrainStore Post Modern ERP V 2.0.5), documentée écran par écran.

**Ouvrir `index.html`** : l'application complète, fonctionnelle sans backend (données de démonstration en mémoire), avec visite guidée, recherche ⌘K, verrouillage de session et bouton **Spec** sur chaque écran.

Spécification backend et base de données : **`ADMIN-BACKEND-DATABASE-SPEC.md`**.

## Structure

```
Administration-Build-Reference/
├── index.html                ← prototype complet (autonome)
├── assets/                   ← app.css · data.js (spec + données) · engine.js
├── 01-Tableau-de-bord/
│   ├── screens/   1 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     1 documents
├── 02-Configuration/
│   ├── screens/   7 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     4 documents
├── 03-Securite/
│   ├── screens/   9 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     5 documents
├── 04-Client-de-messagerie/
│   ├── screens/   4 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     2 documents
├── 05-Surveillance/
│   ├── screens/   4 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     3 documents
├── 06-Espace-personnel/
│   ├── screens/   5 écrans
│   ├── flow/      navigation + cycles de vie
│   └── logic/     4 documents
```

## Menus

### Tableau de bord

L'état de santé de la plateforme en un coup d'œil.

- **Tableau de bord** — Utilisateurs, modules et licences, espace disque, sauvegardes, activité et maintenance.

### Configuration

L'identité de l'entreprise, ses agences, ses devises et ses modèles de documents.

- **Paramétrage** — Les informations légales de l'entreprise, utilisées sur tous les documents, et les règles de sécurité.
- **Devises** — Les monnaies utilisées et leur taux de conversion vers la devise locale.
- **Agences** — Les sites de l'entreprise. Chaque utilisateur est rattaché à une ou plusieurs agences.
- **Modèles de documents** — Les gabarits d'impression de chaque module : en-têtes, pieds de page, tickets, bulletins, factures.

### Sécurité

Qui peut entrer, et ce que chacun peut faire, module par module.

- **Profils** — Les rôles. Chaque profil ouvre des modules, des fonctions dans ces modules, puis des privilèges sur chaque fonction.
- **Utilisateurs** — Les comptes de connexion, leurs profils et les agences où ils peuvent travailler.
- **Modules** — Les modules installés, leurs versions, licences et politiques de sauvegarde.
- **Sauvegardes** — Les points de restauration de chaque module : données (base) ou fichiers (pièces, documents).
- **Import / Export** — Les routines de reprise de données : correspondance entre colonnes d'un fichier et champs des tables.

### Client de messagerie

Les serveurs et comptes e-mail utilisés par l'ERP.

- **Serveurs** — Les serveurs de réception (IMAP / POP) et d'envoi (SMTP) utilisés par l'ERP.
- **Comptes e-mail** — Les boîtes aux lettres reliées aux utilisateurs pour envoyer et recevoir depuis l'ERP.

### Surveillance

Tracer chaque action, la répliquer entre sites, et l'auditer.

- **Déclencheurs** — Les actions à tracer dans l'Historique et à répliquer vers les autres sites.
- **Historique** — Toutes les actions tracées : qui, quand, sur quel site, avec la requête et la réponse.
- **Réplication** — Synchroniser les données de ce site avec le serveur central.

### Espace personnel

Profil, messagerie, calendrier et carnet d'adresses de l'utilisateur connecté.

- **Mon profil** — Mes informations, préférences, signature e-mail et mot de passe.
- **Messagerie** — Lire et envoyer des e-mails et des messages internes sans quitter l'ERP.
- **Calendrier** — Mes tâches et rappels, au mois, avec priorités.
- **Carnet d'adresses** — Contacts publics (partagés) et privés.

## Correspondance avec l'existant

| Existant (V 2.0.5) | Proposition |
|---|---|
| Configuration › Paramétrage, Devises, Agences, Modèle de Documents | Configuration (même découpage) + section Sécurité des sessions |
| Sécurité › Profils, Utilisateurs, Modules, Sauvegardes, Import / Export | Sécurité (même découpage) ; éditeur de privilèges unifié |
| Client de Messagerie › Configuration, Comptes Email | Client de messagerie › Serveurs, Comptes e-mail |
| Surveillance › Déclencheurs, Historique, Réplication | Surveillance (même découpage) |
| Boutons latéraux Vider la cache / les logs / les Brouillons, jauge Espace | Tableau de bord › Maintenance et Espace disque |
| En-tête : Profil, Messages, Calendrier, Carnet d'adresses, Verrouiller l'écran | Espace personnel + verrou de session dans la barre du haut |
