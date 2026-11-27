# Paramétrage

> Configuration · écran `identite-de-l-entreprise` · ancre de l'application : `index.html#conf-parametrage`

## Objectif

Fiche unique de l'entreprise (une ligne par société) et réglages transverses.

## Composition de l'écran



## Paramètres

### Paramétrage de l'entreprise

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Nom de l'entreprise | `nom` | text | Transport Express Cameroun |
| Sigle | `sigle` | text | TEC |
| Raison sociale | `raisonSociale` | text | Transport Express Cameroun SA |
| Activité | `activite` | text | Transport interurbain de voyageurs et messagerie |
| Capital (XAF) | `capital` | number | 250000000 |
| Registre de commerce | `rccm` | text | RC/DLA/2006/B/1234 |
| Numéro de contribuable (NIU) | `niu` | text | M041712345678A |
| Devise locale | `deviseLocale` | select | XAF |

### Coordonnées

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Téléphone | `telephone` | text | +237 233 42 11 11 |
| Fax | `fax` | text | +237 233 42 11 12 |
| E-mail | `email` | text | contact@transport-express.cm |
| Site web | `siteWeb` | text | www.transport-express.cm |
| Boîte postale | `bp` | text | BP 4521 Douala |
| Adresse | `adresse` | text | Boulevard de la Liberté, Akwa, Douala |
| Ville | `ville` | text | Douala |
| Pays | `pays` | select | Cameroun |

### Sécurité des sessions

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Verrouillage après inactivité (min) | `lockMinutes` | number | 30 |
| Longueur minimale du mot de passe | `pwdMin` | number | 8 |
| Expiration du mot de passe (jours) | `pwdExpireDays` | number | 90 |
| Échecs avant verrouillage du compte | `maxEchecs` | number | 5 |
| Sessions simultanées par utilisateur | `sessionMax` | number | 3 |

### Régionalisation

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Langue par défaut | `langue` | select | Français |
| Fuseau horaire | `fuseau` | select | Africa/Douala |
| Format de date | `formatDate` | select | JJ/MM/AAAA |

### Serveur de réplication

| Paramètre | Clé | Contrôle | Valeur par défaut |
|---|---|---|---|
| Nom du serveur | `replServeur` | text | Siège(1) |
| Adresse | `replAdresse` | text | repl.transport-express.cm |
| Identifiant du site | `replIdentifiant` | text | bafoussam-2 |

## Règles de gestion

- NIU : 14 caractères alphanumériques (format DGI).
- Changer la devise locale est interdit dès qu'une écriture existe (G-Accounting).
- Mot de passe minimal ≥ 8.
- Les paramètres sont versionnés (qui, quand, quoi).

## Implémentation

- Model `CompanySettings` 1-1 `Company` + `CompanySettingsVersion`.

### Front-end

- Route Angular `/conf/conf-parametrage` (ou Next.js `app/conf/conf-parametrage/page.tsx`).
- Composants : `PageHeader`, composants dédiés (voir ci-dessus).
- Confirmations via `AlertDialog` ; retours via `Toast` (îlot).

## Liens

- Arrive depuis : Devises, Modèles de documents, Réplication
- Mène vers : Devises, Modèles de documents, Réplication
