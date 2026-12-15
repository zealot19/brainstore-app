# Vérification de l’édition 2.0 / Edition 2.0 verification

Date: 15 December 2026. Application source baseline: `40640f5` (subsequent changes in this delivery are documentation only).

## Ce qui a changé

Les résumés de menus de l’édition 1.1 ont été remplacés par six guides français et six guides anglais séparés. Les tâches sont classées par fréquence ; chacune fournit rôle, objectif, prérequis, étapes, résultat et dépannage. Les références de configuration décrivent tous les champs exportés des formulaires, leurs choix et conditions. Les guides contiennent une FAQ et un glossaire. Les tâches commencent sur une nouvelle page ; les longues tables ont une suite identifiée. Les signets et renvois internes facilitent l’accès.

La matrice distingue les procédures rédigées des fiches composées depuis les métadonnées du code. Une correspondance de fonction n’est ni une preuve de justesse métier ni un essai d’utilisation.

## Contrôles techniques

- `compose.py` génère les deux langues depuis les mêmes procédures bilingues et les inventaires du code.
- `validate.py` contrôle les cinq parties, les étapes, les identifiants uniques, les tableaux requis, les fichiers FAQ/glossaire et la correspondance des 409 commandes de création/actions recensées sur 135 écrans standard.
- Construction des douze PDF avec Markdown 3.11.4, Playwright Core et Google Chrome.
- `check_pdfs.py --annotate`, avec PyMuPDF 1.28.2 : signet pour chaque tâche, destinations internes valides, limites du texte sur chaque page, absence de Markdown gras non rendu et de caractère de remplacement. Il ajoute les étiquettes de continuation.
- Inspection visuelle des planches de pages denses et médianes des douze guides, plus contrôle en pleine page des tableaux longs et de la tâche de prime. Le marqueur requis a été corrigé après cette inspection. La capture de paie française et anglaise est actuelle ; le cadre rouge est ajouté par la mise en page du manuel.

| PDF | Pages | Task bookmarks | Internal links |
|---|---:|---:|---:|
| fr/01-prise-en-main.pdf | 23 | 17 | 28 |
| fr/02-administration.pdf | 55 | 45 | 58 |
| fr/03-transport.pdf | 152 | 128 | 140 |
| fr/04-commerce.pdf | 188 | 167 | 175 |
| fr/05-rh-paie.pdf | 118 | 98 | 117 |
| fr/06-comptabilite.pdf | 47 | 37 | 50 |
| en/01-prise-en-main.pdf | 22 | 17 | 28 |
| en/02-administration.pdf | 55 | 45 | 58 |
| en/03-transport.pdf | 152 | 128 | 140 |
| en/04-commerce.pdf | 185 | 167 | 175 |
| en/05-rh-paie.pdf | 117 | 98 | 117 |
| en/06-comptabilite.pdf | 45 | 37 | 50 |

Total: **1159 pages**, **492 procédures par langue**, dont **207 rédigées** et **285 fiches de référence composées**. Chaque guide est téléchargeable séparément ; les utilisateurs consultent les tâches de leur poste plutôt que lire l’ensemble.

## Vérifications ciblées dans l’application locale

Société de démonstration Amour Mezam, compte d’administration, consultation et génération d’états. Ces essais ont été effectués par l’assistant, pas par un débutant :

| Procédure | Actions vérifiées | Résultat constaté |
|---|---|---|
| TAL-05, prime du mois | Vue Variables du mois, mois, salarié, flèche Ajouter et Enregistrer, contrôles FR et EN | Commandes retrouvées et capture annotée. Aucune prime enregistrée pour ce contrôle. |
| TAL-REPORT-personnel | Liste Personnel employé, Actualiser | Filtre conservé, 19 lignes de salariés. |
| MER-REPORT-articles | État Fiche de prix, Générer | Titre Fiche de prix, 4 lignes. |
| EQU-REPORT-balance | Dates 01/01/2026–31/12/2026, Générer | 29 lignes, mention Balance équilibrée, totaux débit/crédit égaux. |

Les erreurs de connexion de l’extension navigateur ont nécessité une reconnexion ; le dernier parcours de balance a ensuite été effectué et son résultat relu. Aucun paiement, mouvement de stock, envoi externe ou restauration n’a été réalisé pour ces contrôles.

## Limites et validation utilisateur restante

**Aucun essai avec un utilisateur débutant n’a été réalisé.** [ESSAI-DEBUTANT.md](ESSAI-DEBUTANT.md) fournit trois consignes, un protocole sans aide et une grille vierge. Ne pas assimiler les parcours techniques ci-dessus à cet essai.

La couverture comptée porte sur la création et les actions déclarées des écrans standard. Elle ne démontre pas chaque combinaison de droits, agence, état, modification de fiche ou écran personnalisé. Les rôles ont besoin d’être éprouvés séparément avec les personnes qui occupent ces postes.

Les guides couvrent les utilisateurs et responsables d’entreprise. Un manuel opérateur distinct reste nécessaire pour l’hébergement, le provisionnement des institutions/offres, le déploiement/licence des modules et la reprise de réplication. Certains contrôles de l’application restent en français faute de traduction ; les commandes sont citées telles qu’affichées.

La réception d’e-mails/SMS externes, les imprimantes physiques, les restaurations effectives et la conformité réglementaire ne sont pas attestées. Les limites connues de bagages à destination, de concurrence SQLite, de congés et de lots comptables partiels sont expliquées dans les guides concernés.

## Livraison et sources

Les archives FR et EN contiennent chacune les six PDF et les notes de livraison. L’archive Sources contient les procédures bilingues, Markdown générés, inventaires, styles, scripts et illustrations utiles. Les archives sont relues avec `ZipFile.testzip()` ; les empreintes sont dans `delivery-manifest.json`. Aucun identifiant de connexion n’est livré ici.
