# Brainstore ERP — English translation audit

**Audit date:** 28 November 2026 (Africa/Douala)  
**Application:** http://127.0.0.1:8000/  
**Interface language:** EN · English, confirmed in the application language selector.  
**Method:** Live browser inspection under the current administrator session.

## Result

English mode is incomplete in **all five modules**. Navigation and many basic forms are translated, but French remains in detail views, empty states, generated statements, table headings, totals, help text, placeholders, accessibility labels, system reference labels, and stored activity descriptions. Some English translations also use the wrong meaning for their context.

All **173 distinct sidebar navigation pages** were opened and inspected: Transport 51, Administration 19, HR & Payroll 39, Accounting 14, and Business 50. Initial creation forms were inspected where available; six Accounting statements and eight Business statistics reports were also generated on screen. This is complete coverage of the discovered sidebar pages, **not a claim that every possible conditional state or workflow was exercised**.

The most affected areas are:

1. **HR Employee File:** many core labels and summaries remain French.
2. **Business Point of Sale:** French basket, payment, tax and empty-state text.
3. **Reports throughout the app:** French date-range text, filter defaults, empty states, totals and generated titles.
4. **Reference data used across modules:** partially translated payroll, accounting, operation and product labels.
5. **Administration personal tools and settings:** French messaging, calendar and explanatory text.

## Scope and interpretation

- Findings below reproduce observed text. Paths are relative to the application URL above; open the path and keep English selected to reproduce.
- **P1:** core workflow, significant comprehension issue, or misleading wording. **P2:** ordinary visible translation gap. **P3:** tooltip, abbreviation, accessibility or presentation issue.
- **UI** means application labels or guidance. **Reference data** means editable/system-provided labels displayed from records. **Historical text** means previously stored generated descriptions. These need different fixes.
- Personal names, branch names, company names, record identifiers, test descriptions and official organisation names are not automatically translation defects. For example, `Siège social`, `Ma société`, `ADMINISTRATEUR`, and the full CNPS organisation name may be stored business data. Do not blindly translate them.
- Template-variable names, formula variables, ISO currency codes and database/action identifiers should remain stable. Translate surrounding prose, not machine identifiers.
- Printed-document language is a separate setting in Administration. This audit primarily concerns the English interface and report previews shown inside it. Printer output, downloaded PDFs/CSV files and outbound SMS delivery were not verified.
- No business records were submitted, payments processed, payroll run, messages sent, permissions changed, or records deleted. Report generation was read-only. Opening an unsaved form may invoke the app's normal draft behaviour.

## Cross-module findings

| ID | Priority | Location | Observed text | Suggested correction / handling |
| --- | --- | --- | --- | --- |
| X01 | P3 | Shared sidebar collapse control | Tooltip `Réduire la barre latérale` while the accessible label is English | `Collapse the sidebar`; translate title and accessible label consistently. |
| X02 | P2 | Accounting financial statements (6 pages) and Business statistics (8 pages), before Generate | `Aucun état généré` / `Choisissez les paramètres puis « Générer ».` | `No report generated` / `Choose the settings, then select “Generate”.` |
| X03 | P2 | All 11 Transport statistics pages | `Du`, `Au`; report caption `du … au …` | `From`, `To`; `from … to …`. |
| X04 | P2 | HR reports | Filter defaults such as `Branch : tous`, `Status : tous`, `Scheme : tous` | `Branch: All`, `Status: All`, `Scheme: All`; apply to every selector. |
| X05 | P2 | HR reports | `Printed on … par admin` | `Printed on … by admin`. |
| X06 | P2 | Generated Accounting and Business reports, HR Expense sheet | Date captions `du … au …`; Business Stock uses `au …` | `from … to …` and `as at …`. Company names in the same caption are separate stored data. |
| X07 | P2 | List-summary footers across Payroll, Accounting and Business | `Montant (page)`, `Reste (page)`, `Solde (page)`, etc. | Localise the summary component's metric labels; see module-specific rows. |
| X08 | P3 | English-mode numeric displays | Examples include `2,5`, `4,2 %`, `20,0 %`, and French-style grouped amounts | Review against the intended English regional number format. This is a locale-consistency issue, not proof of a missing string translation. Preserve a user-selected regional format if intentional. |

## Administration

| ID | Priority / type | Page / surface | Observed text | Suggested English / action |
| --- | --- | --- | --- | --- |
| A01 | P2 UI | `/administration/` disk and maintenance metrics | `0 % de 1000 Mo`, `0,1Mo`, `0,0 Mo` | `0% of 1000 MB`, `0.1 MB`, `0.0 MB`. |
| A02 | P2 Historical text | `/administration/` Recent activity; `/surveillance/historique/` | `Privilèges modifiés`, `Journal QAJ fermé`, `Lignes du modèle QAMOD modifiées (2)`, `pièce`, `Contre-passation de …` | `Permissions changed`, `Journal QAJ closed`, `Template QAMOD lines changed (2)`, `document`, `Reversal of …`. Existing event descriptions may need structured rendering or a deliberate migration. |
| A03 | P2 UI | `/configuration/parametrage/` logo | `Logo actuel : …` | `Current logo: …`. Keep the filename unchanged. |
| A04 | P1 UI | Same page, Regionalisation | `Factures, bulletins, reçus, tickets et états imprimés sont édités dans cette langue, quelle que soit la langue d'interface de l'utilisateur.` | `Invoices, payslips, receipts, tickets and printed reports use this language, regardless of the user's interface language.` |
| A05 | P2 UI | Same page, Replication server | `Identifie ce site auprès du serveur central. Les échanges se pilotent dans Surveillance › Réplication.` | `Identifies this site to the central server. Manage exchanges in Monitoring › Replication.` |
| A06 | P2 UI | Same page, history | `HISTORIQUE DES ENREGISTREMENTS`, `Version enregistrée` | `SAVE HISTORY`, `Saved version`. |
| A07 | P2 UI / enum | `/configuration/modeles/`, list and New form | Document type `ENTETE` alongside `FOOTER` | Display `HEADER` / `Header`; preserve the internal enum value. |
| A08 | P3 UI | `/securite/utilisateurs/` New; dashboard New user | Title option `M.` alongside `Mrs` | `Mr`. |
| A09 | P3 UI | `/securite/sauvegardes/` | Size `0,1 Mo` | `0.1 MB` under the intended English number locale. |
| A10 | P2 UI | `/surveillance/declencheurs/` New | Default message `{utilisateur} a exécuté {fonction} sur {action} #{id}` | `{utilisateur} executed {fonction} on {action} #{id}`. Keep token names intact. |
| A11 | P3 UI | `/surveillance/historique/` date-control accessible labels | `Du`, `Au` | `From`, `To`. |
| A12 | P2 UI | `/surveillance/replication/` Progress | `Ce site est le serveur central : ce sont les agences qui envoient et reçoivent.` | `This site is the central server; branches send and receive data.` |
| A13 | P2 UI | `/moi/profil/` time-zone option | `Celui de la société (Africa/Douala)` | `Company time zone (Africa/Douala)`. |
| A14 | P3 UI | Same page, signature field accessible label | `Signature e-mail` | `E-mail signature`. |
| A15 | P1 UI | `/moi/messagerie/` empty states | `Dossier vide`, `Aucun compte e-mail relié à votre utilisateur.`, `Aucun message sélectionné` | `Folder empty`, `No e-mail account is linked to your user account.`, `No message selected`. |
| A16 | P2 UI | `/moi/calendrier/` grid and pending tasks | `Mar` for Tuesday; `Rien en attente` | `Tue`; `Nothing pending`. |
| A17 | P2 UI | Calendar → New task | `Partir d'une tâche prédéfinie`, `Titre *`, `Très basse`, `Enregistrer comme tâche prédéfinie` | `Start from a predefined task`, `Title *`, `Very low`, `Save as a predefined task`. |
| A18 | P3 UI | Country selectors in Settings, Branches and HR Staff | `RCA` | `Central African Republic` (or `CAR` if abbreviations are intentional). |

**Reference content to review, not automatically translate:** standard document-template labels (`Entête de page standard`, `Pied de page standard`), import-routine labels (`Importer les agences`, `Importer les contacts`), profile descriptions (`Accès complet au module Administration.`), and the administrator's stored job title. These appear in an English interface, but their editability means the data/localisation policy must be decided first.

## G-Booking / Transport

| ID | Priority / type | Page / surface | Observed text | Suggested English / action |
| --- | --- | --- | --- | --- |
| T01 | P2 UI / generated text | `/transport/` To process | `Explication attendue · …`, `Manquant de caisse de … XAF` | `Explanation required · …`, `Cash shortage of … XAF`. The shortage subject also appears in Explanation requests; review stored versus newly generated text. |
| T02 | P2 UI | `/transport/configuration/parametrage/` introduction | `numérotation de l'agence SIEGE` | `numbering for branch SIEGE`. |
| T03 | P1 UI | Same page, Parcel and baggage pricing guidance | `Price proposé = minimum du type + kg supplémentaires + part de la valeur, × coefficient au-delà du seuil de distance, arrondi à 500 et borné par le type.` | `Suggested price = the type's minimum charge + additional kilograms + a share of declared value, multiplied by the coefficient beyond the distance threshold, rounded to the nearest 500 and constrained by the type's limits.` Confirm the exact rounding rule with implementation before finalising this wording. |
| T04 | P2 UI | `/transport/configuration/vehicules/` Documents column | `4 à jour` | `4 up to date`. |
| T05 | P2 UI | `/transport/configuration/documents/` status | `Valide` | `Valid`. Record references containing French are separate data. |
| T06 | P2 UI | `/transport/voyages/planification/` table heading | `Horaire` | `Schedule` or `Time`. |
| T07 | P2 UI | Scheduling and Trips → New → Staff | Driver option includes `(Chauffeur)` | `(Driver)`; translate the displayed position label. |
| T08 | P3 UI | Layout selectors in Vehicles, Commissions, Road fees, Scheduling and Trips forms | `QA Test Bus Plan (7 places)` | `QA Test Bus Plan (7 seats)`. |
| T09 | P1 UI | `/transport/billetterie/vente/` no-departure message | `Pas de voyage Classique ce jour-là sur ce trajet.` | `No Standard trip on this route on that date.` Use the actual translated class name dynamically. |
| T10 | P2 UI | Ticket sales → payment/session area | `Session SESS002/26 ouverte` | `Session SESS002/26 open`. |
| T11 | P2 UI | `/transport/billetterie/billets/` table | `N° billet` | `Ticket no.` |
| T12 | P2 UI | `/transport/billetterie/fidelite/` table | `Dernier cadeau` | `Last gift` or `Last reward`, consistent with programme terminology. |
| T13 | P3 UI | `/transport/bagages/bagages/` table | `N° ticket`, `Nb` | `Baggage tag no.` (confirm intended identifier), `Qty`. |
| T14 | P2 UI | `/transport/colisage/colis/` table | `N° colis`, `Saisi le` | `Parcel no.`, `Recorded on`. |
| T15 | P2 UI | `/transport/colisage/expedition/` | `Chargés sur SIEGE0001/26 · 0` | `Loaded onto SIEGE0001/26 · 0`. |
| T16 | P2 Reference data | Operation types list, Road fees New, Treasury Operations New | `Remboursement réservation`, `Autres frais de route`, `Péage`, `Rabatteur`, `Ration équipage` | `Reservation refund`, `Other road fees`, `Toll`, `Passenger recruiter` (confirm local business term), `Crew meals`. Use locale-aware labels for system records. |
| T17 | P2 UI / reference data | `/transport/tresorerie/operations/` | Group `Paie et personnel`; labels `Contre-passation …`, `Prêts / avances sur salaire …` | `Payroll and staff`; `Reversal …`; `Loans / salary advances …`. Distinguish group labels from stored historic operation descriptions. |
| T18 | P2 UI | `/transport/communication/envoi/` message counter | `0 caractère(s) · 1 SMS` | `0 characters · 1 SMS`; use pluralisation. |
| T19 | P2 UI | Same page, contact-entry placeholder | `Un contact par ligne : Nom ; téléphone` | `One contact per line: Name; phone`. |
| T20 | P2 Customer-facing reference content | `/transport/communication/modeles/` | Six built-in SMS message bodies remain French (`Bonjour … votre bagage …`, `votre colis …`, `votre billet …`, cancellation, parcel availability, delay) | Provide message templates by recipient/document language. Interface language alone should not silently change the language sent to customers. Preserve all substitution tokens. |
| T21 | P2 UI | All 11 `/transport/statistique/…/` pages | `Du`, `Au`, `du … au …` | `From`, `To`, `from … to …` (X03). |
| T22 | P2 UI | Statistics Revenue and Tax statement | Origin/nature `Billet` | `Ticket`. |
| T23 | P3 UI | Transport sidebar and statistics section | `Statistic` / `STATISTIC` | `Statistics` / `STATISTICS`. This is English terminology quality rather than untranslated French. |

### Transport terminology problems

- **My cash desk** (`/transport/tresorerie/ma-caisse/`): `Background` is misleading for the opening cash float. Use **Opening float**. Cash-count denominations labelled `Ticket 10 000` and `Voucher 500` should be reviewed as **10,000 banknote** and **500 coin** where those are the denominations intended.
- **Crew**: `Conveyor` is a literal translation likely intended to mean **Bus attendant** or **Conductor**. Confirm the actual role before selecting one term.
- **Sales journals**: two different status filters both render as `Closed`. Review their underlying meanings and give them distinct English labels; the audit did not change either status.

## G-HR & Payroll

| ID | Priority / type | Page / surface | Observed text | Suggested English / action |
| --- | --- | --- | --- | --- |
| H01 | P2 UI | `/rh/` dashboard introduction | `paie de November 2026 en préparation` | `November 2026 payroll in preparation`. |
| H02 | P3 UI | Same page, payroll-cost chart | Two consecutive months show `Jun`, `Jun` | Verify the June/July label mapping; expected `Jun`, `Jul`. |
| H03 | P2 Reference data | Grades list and selectors in contracts/promotions/reports | `Apprentis`, `Manœuvres`, `Ouvriers`, `Ouvriers qualifiés`, `Agents de maîtrise`, `Techniciens`, `Cadres moyens`, `Cadres supérieurs 1/2/3` | `Apprentices`, `Labourers`, `Workers`, `Skilled workers`, `Supervisors`, `Technicians`, `Middle managers`, `Senior managers 1/2/3`; confirm collective-agreement terminology. |
| H04 | P2 Reference data | Contract types and their selectors | `Contrat à durée déterminée`, `Contrat à durée indéterminée`, `Travail occasionnel`, `Travail saisonnier`, `Travail temporaire` | `Fixed-term contract`, `Permanent contract`, `Casual work`, `Seasonal work`, `Temporary work`. |
| H05 | P2 Reference data | Expense types, dashboard Latest payments, Payments form/list, Expense sheet | `Cotisations CNPS`, `Frais de formation du personnel`, `Impôts et taxes sur salaires`, `Indemnités de fin de contrat`, `Prêts / avances sur salaire`, `Rémunération des salaires` | `CNPS contributions`, `Staff training costs`, `Payroll taxes`, `End-of-contract benefits`, `Loans / salary advances`, `Salary payments`. Expense types explicitly mark these as `System`. |
| H06 | P2 Reference data | Salary bases and deduction selectors | `Base cotisable CNPS`, `Base allocation congé`, `Base imposable IRPP`, `Base indemnité de retraite` | `CNPS contribution base`, `Leave allowance base`, `IRPP taxable base`, `Retirement benefit base`. Keep base codes unchanged. |
| H07 | P2 Reference data | Salary benefits and Pay elements | `Prime d'ancienneté`, `Prime d'assiduité`, `Prime de caisse`, `Prime d'outillage`, `Prime de risque`, `Prime de rendement`, `Indemnité de transport`, `Indemnité de logement`, `Avantage véhicule`, `Allocation 13e months` | `Seniority bonus`, `Attendance bonus`, `Cash-handling allowance`, `Tool allowance`, `Risk allowance`, `Performance bonus`, `Transport allowance`, `Housing allowance`, `Company vehicle benefit`, `13th-month allowance`. |
| H08 | P2 Reference data | Payroll deductions | `CNPS — Pension vieillesse (PVID)`, `CNPS — Prestations familiales`, `CNPS — Accidents du travail (groupe A)`, `Impôt sur le revenu des personnes physiques`, `Centimes additionnels communaux (10 % IRPP)`, `Crédit foncier`, `Fonds national de l'emploi`, `Redevance audiovisuelle`, `Taxe de développement local`, `Mutuelle solidarité` | Add accurate English display names while preserving recognised statutory acronyms and official references. For example `CNPS — Old-age pension (PVID)`, `CNPS — Family benefits`, `Personal income tax`, `Local development tax`. Validate statutory terminology before release. |
| H09 | P2 Reference data | Leaves of absence; Absences form | `Décès conjoint / enfant`, `Déménagement`, `Mariage de l'employé`, `Naissance d'un enfant`; suffix `(5 j)` | `Death of spouse / child`, `Moving home`, `Employee's marriage`, `Birth of a child`; `(5 days)`. |
| H10 | P2 Reference data | Timetable, Positions and Transfers/Promotions selectors | `Roulement chauffeurs` | `Driver shifts`. |
| H11 | P2 Reference data | Scales; deduction/regulation selectors | `Majoration congé annuel (jours par ancienneté)`, `Indemnité de licenciement (% par année d'ancienneté)`, `Impôt sur le revenu des personnes physiques (annuel)`, `Redevance audiovisuelle (mensuel, montant fixe)`, `Taxe de développement local (mensuel, montant fixe)` | `Additional annual leave (days by length of service)`, `Severance pay (% per year of service)`, `Personal income tax (annual)`, `Audiovisual levy (monthly, fixed amount)`, `Local development tax (monthly, fixed amount)`. |
| H12 | P1 UI | `/rh/dossier/` Employee File controls | `Changer de salarié…`, accessible label `Changer de salarié`, tabs/buttons `Expériences`, `Études`, `Enfants` | `Change employee…`, `Change employee`, `Experience`, `Education`, `Children`. |
| H13 | P1 UI | Same page, identity | `Né(e) le`, `à`, `ans`, `statut civil`, `enfant(s)`, `non renseigné`, `À prévenir`; country displays `Cameroun` | `Born on`, `in`, `years`, `marital status`, `child/children`, `Not provided`, `Emergency contact`; `Cameroon` when localised as a country label. |
| H14 | P1 UI | Same page, contract summaries | `Embauche · début`, `Grade · catégorie`, `non catégorisé`, `Congé`, `Droit … j · pris … j · solde … j`, `Prêts en cours`, `Dernier bulletin`, `(simulé)`, `Contrats successifs` | `Hire date · start`, `Grade · category`, `Uncategorised`, `Leave`, `Entitlement … days · taken … days · balance … days`, `Outstanding loans`, `Latest payslip`, `(simulated)`, `Contract history`. |
| H15 | P2 UI | `/rh/personnel-employe/` New contract summary | `Brut mensuel estimé 0`, `Minimum catégoriel 0` | `Estimated monthly gross 0`, `Category minimum 0`. |
| H16 | P2 UI | `/rh/stagiaires/` table | `Diplôme` | `Qualification` or `Diploma`. |
| H17 | P2 UI | Leave, Absences and Promotions New forms | `Choisissez une personne` | `Choose a person` or consistently `Select an employee`. |
| H18 | P3 UI | Leaves of absence and Suspensions forms | Unit suffix `j` | `days` (or `d` if consistently defined). |
| H19 | P2 Reference data | Non-working days | `Noël`, `Assomption`, `Fête nationale`, `Fête du Travail`, `Fête de la Jeunesse`, `Jour de l'An` | `Christmas`, `Assumption`, `National Day`, `Labour Day`, `Youth Day`, `New Year's Day` for system holiday labels; preserve custom user-entered reasons. |
| H20 | P2 UI | `/rh/promotions/` table | `Nouveau poste`, `Salaire` | `New position`, `Salary`. |
| H21 | P2 UI | `/rh/missions/` table | `Lieu` | `Location`. |
| H22 | P2 UI | `/paie/elements/` assigned element control | `retirer` | `Remove`. |
| H23 | P2 UI | `/paie/prets/` table and totals | `Intérêt`, `Mensualité`, `Montant (page)`, `Mensualité (page)`, `Reste (page)` | `Interest`, `Monthly instalment`, `Amount (page)`, `Monthly instalments (page)`, `Remaining balance (page)`. |
| H24 | P2 UI | Loans / Advances → New helper | `Saisissez la personne et le montant` | `Select a person and enter the amount`. |
| H25 | P2 UI | `/paie/paiements/` footer | `Montant (page)` | `Amount (page)`. |
| H26 | P2 UI | All five HR reports | `… : tous`, `Printed on … par admin` | Translate as X04 and X05. |
| H27 | P2 UI | Expense sheet | `Du`, `Au`, `du … au …`, `Sous-total …` | `From`, `To`, `from … to …`, `Subtotal …`. |
| H28 | P2 UI / classification | Staff list, intern row | `Stagiaire` | `Intern`. |
| H29 | P1 UI | E-filing | `⚠ manquant`; `1 salarié(s) sans n° CNPS : à compléter avant dépôt. Employeur CNPS —` | `⚠ Missing`; `1 employee is missing a CNPS number. Complete it before filing. Employer CNPS no.: —`. Use singular/plural messages. |

### HR wording problems

- Payroll deductions has two distinct type choices both labelled **Tax**. Review whether the source concepts require **Tax** and **Levy** (or other distinct terms).
- Transfers → New has a type option **Allowance** in a list with Transfer and Secondment. This likely needs **Assignment**; verify the source value before changing.
- Salary benefits → New has a salary-base option **Time** where **Hour** appears intended.
- The attendance legend uses codes derived from French concepts (for example `C` for leave and `J` for justified absence). These are not automatically defects if intentionally stable; document them consistently or localise both codes and legend together.

## G-Accounting

| ID | Priority / type | Page / surface | Observed text | Suggested English / action |
| --- | --- | --- | --- | --- |
| C01 | P1 UI | `/comptabilite/` dashboard introduction | `(1 postérieure(s) non comprise(s))`, `résultat provisoire bénéficiaire de … XAF` | `(1 later entry excluded)`, `provisional profit of … XAF`. |
| C02 | P2 UI | Same page, Treasury KPI | `dont découverts … XAF` | `including overdrafts of … XAF`. |
| C03 | P1 UI | Same page, To process | `2 écriture(s) à valider`, `Brouillons de l'exercice 2026`, `Compte de trésorerie créditeur`, `Découvert de … (classé en trésorerie-passif au bilan)`, `1 écriture(s) datée(s) après le …`, `Validées mais postérieures à l'arrêté : non comprises dans ce tableau de bord` | `2 entries awaiting validation`, `Fiscal year 2026 drafts`, `Treasury account with a credit balance`, `Overdraft of … (classified as a cash liability on the balance sheet)`, `1 entry dated after …`, `Validated entries dated after the reporting cut-off are excluded from this dashboard`. |
| C04 | P2 UI | Settings → Numbering | `%n = numéro séquentiel complété à la taille, %Y = année sur 4 chiffres, %y %m %d %H %M %S = date et heure. Exemple : 00377/2026. Le dernier numéro porte sur l'exercice courant.` | `%n = sequence number padded to the specified length; %Y = four-digit year; %y %m %d %H %M %S = date and time. Example: 00377/2026. The last number applies to the current fiscal year.` Preserve format tokens. |
| C05 | P2 Reference data | Chart of accounts, reports and account selectors | Examples: `Comptes de ressources durables`, `Capital souscrit, appelé, versé, non amorti`, `Compte de l'exploitant`, `Réserve légale`, `Réserves statutaires ou contractuelles`, `Autres réserves`, `Caisse siège social`, `Fournitures non stockables — eau` | Provide English titles for standard SYSCOHADA accounts; preserve account numbers and user-defined account titles. This affects more than the first list page. |
| C06 | P2 Reference data | Entry templates and New entry selector | `Achat de carburant`, `Facture fournisseur (services)`, `Affectation du result`, `Dotation aux amortissements`, `Liquidation de TVA mensuelle`, `Collection client`, `Règlement fournisseur`, `Versement caisse → banque` | `Fuel purchase`, `Supplier invoice (services)`, `Profit appropriation`, `Depreciation charge`, `Monthly VAT settlement`, `Customer receipt`, `Supplier payment`, `Cash deposit to bank`. |
| C07 | P2 Reference data | Journals, Operations filters, statement filters, New entry | `Recettes G-Booking`, `Salaires (G-HR & Payroll)`, `Ventes et prestations` | `G-Booking revenue`, `Salaries (G-HR & Payroll)`, `Sales and services`. |
| C08 | P2 UI / historical text | Operations | Footer `Montant (page)`; reversal description `Contre-passation de …` | `Amount (page)`; `Reversal of …`. Review existing stored reversal labels separately. |
| C09 | P2 UI | All six Financial statements, initial state | `Aucun état généré`, `Choisissez les paramètres puis « Générer ».` | See X02. |
| C10 | P2 UI | Generated Account statement | `SOLDE ANTÉRIEUR`, `SOLDE FINAL`, `Solde antérieur`, `Total des mouvements` | `OPENING BALANCE`, `CLOSING BALANCE`, `Opening balance`, `Total movements`. |
| C11 | P2 UI | Generated Account statement, Journal, General ledger, Trial balance and Income statement | `du … au …` | `from … to …`. |
| C12 | P1 mistranslation | Generated Balance sheet | Assets section and column labelled `Active` / `ACTIVE` | `Assets` / `ASSETS`. `Actif` is being translated with the wrong accounting meaning. |
| C13 | P2 mistranslation | Operations → New entry | Balancing action labelled `Trial balance Alt E` | Likely `Balance entry` / `Balance`; confirm action behaviour before final wording. A trial balance is a financial statement, not the action of balancing entry lines. |

## G-Business

| ID | Priority / type | Page / surface | Observed text | Suggested English / action |
| --- | --- | --- | --- | --- |
| B01 | P2 UI | `/commerce/` dashboard | `Chiffre d'affaires … XAF`, `Aucune facture échue` | `Revenue … XAF`, `No overdue invoices`. |
| B02 | P2 accessibility | Settings → numbering controls | `Génération Client`, `Taille Client`, `Dernier numéro Client`, equivalent French names for supplier, sales rep, bank, cash desk, item, packaging, warehouse, documents and treasury entries | Translate the complete accessible names, e.g. `Customer generation mode`, `Customer number length`, `Last customer number`. Translating only visible headings is insufficient. |
| B03 | P2 UI | Customers / Suppliers totals | `Créances (page)`, `Dettes (page)` | `Receivables (page)`, `Payables (page)`. |
| B04 | P2 UI | Banks / Cash desks totals | `Solde (page)` | `Balance (page)`. |
| B05 | P2 Reference data | Families list and item/packaging/statistics selectors | `Location de véhicules`, `Lubrifiants et fluides`, `Pièces détachées`, `Pneumatiques`, `Recettes réservations, bagages et colis`, `Réparation et maintenance`, `Services de transport` | `Vehicle rental`, `Lubricants and fluids`, `Spare parts`, `Tyres`, `Reservation, baggage and parcel revenue`, `Repairs and maintenance`, `Transport services`, for system defaults. |
| B06 | P3 Reference data | Units list and selectors | `Fût`, `Kilomètre` | `Drum`, `Kilometre`. `Kilogramme` and `Litre` are valid British English spellings. |
| B07 | P1 mistranslation | Promotions and sales | List filter `Balance`; New form type `Trial balance` | Use `Sale` / `Clearance sale` for the sale/markdown concept; the exact label should match the source enum. |
| B08 | P2 UI | Items list and New item | `Valeur stock (page)`, `Marge unitaire 0 XAF` | `Stock value (page)`, `Unit margin 0 XAF`. |
| B09 | P2 Reference data | Items and generated Item list | `Recettes de bagages`, `Recettes de messagerie (colis)`, `Recettes de billetterie` | `Baggage revenue`, `Parcel revenue`, `Ticket revenue` for the built-in service items. |
| B10 | P2 UI | Inventory / Stock history totals | `Valeur (page)`, `Marge (page)` | `Value (page)`, `Margin (page)`. |
| B11 | P2 UI | Purchase and Sales Quote, Orders, Deliveries, Returns, Invoices, Credit notes; Subscription lists | `Montant TTC (page)` | `Amount incl. tax (page)`. Price-request lists do not show this total. |
| B12 | P2 UI | Purchase/Sales Invoices and Final subscription invoices | `Reste dû (page)` | `Amount due (page)`. |
| B13 | P1 mistranslation | Sales → Orders → New order | Heading `Purchase order` | `Sales order`. The same heading is appropriate in Purchases, but not in Sales. |
| B14 | P2 UI | Point of Sale | `Caisse QACASH · …` | `Cash desk QACASH · …`. Keep the stored cash-desk description unchanged. |
| B15 | P1 UI | Point of Sale, item area | `Aucun article vendable : créez vos articles avec un prix de vente.` | `No items available for sale. Create items with a selling price.` |
| B16 | P1 UI | Point of Sale, basket | `0 ligne(s)`, `Panier vide`, `Touchez un article pour l'ajouter.` | `0 lines`, `Basket empty`, `Select an item to add it.` |
| B17 | P1 UI | Point of Sale, payment/tax summary | `HT 0 · TVA 0`, `Montant perçu` | `Excl. tax 0 · VAT 0`, `Amount received`. |
| B18 | P2 UI | Point of Sale, today's sales | `Aucune vente aujourd'hui` | `No sales today`. |
| B19 | P2 UI | All five miscellaneous-operation lists and both payment lists | `Montant (page)` | `Amount (page)`. |
| B20 | P2 Reference data | Operation configuration and expense/revenue forms | `Lavage`, `Facture électricité`, `Fournitures d'entretien`, `Fournitures de bureau`, `Location de bâtiment`, `Sous-traitance générale`, `Travaux, matériels et équipements`, `Études et prestations de service reçues`, plus French receipt types | Examples: `Vehicle washing`, `Electricity bill`, `Cleaning supplies`, `Office supplies`, `Building rental`, `General subcontracting`, `Works, materials and equipment`, `Studies and services received`. Add locale-aware names for the seeded operation types. |
| B21 | P1 enum corruption / mistranslation | New miscellaneous-operation forms → Currency | Options include `XAF`, `USD`, **`HEADER`**, `GBP` | Investigate `HEADER`; it is not an ISO currency code and likely reflects an over-broad translation of `EUR`. Confirm the underlying value and display the actual currency code unchanged. Do not infer the stored value solely from this label. |
| B22 | P2 UI | All eight Business statistics pages, initial state | French empty-state messages | See X02. |
| B23 | P2 UI | Generated Partners default report | `Balance clients` | `Customer balances`. |
| B24 | P2 UI | Generated Treasury | `SOLDE FINAL`; generated row `Encaissements billetterie, bagages et colis` | `CLOSING BALANCE`; `Ticket, baggage and parcel receipts`. |
| B25 | P2 UI | Generated Purchases | `État des achats par fournisseur`, KPI/table `HT` | `Purchases by supplier`, `Excl. tax`. |
| B26 | P2 UI | Generated Sales | `État des ventes par client`, KPI/table `HT` | `Sales by customer`, `Excl. tax`. |
| B27 | P2 UI | Generated reports | French date captions; Stock `au …` | See X06. |

### Business wording problems

- Quote/order/invoice forms use **Net pay** for the final document total. Prefer **Amount payable** or **Total due**; “net pay” suggests payroll.
- Document discount type **Constant** is less clear than **Fixed amount**.
- Some empty lists advise “Create the first record with ‘New’” although no New control exists there (for example stock movement/history and final subscription invoices). This is a contextual copy issue rather than untranslated French.
- Unit code `p` is displayed as **Document**. Confirm whether the intended unit is **Piece**; do not change the stored unit code based solely on this audit.

## Recommended fixes

1. Fix the P1 workflow labels first: Employee File, Point of Sale, report instructions, E-filing warning, sales-order heading, assets label, promotion type and currency option.
2. Fix shared components next: date-range captions, list-total metrics, report empty states, print attribution, status labels and accessibility attributes. This removes repeated defects on many pages at once.
3. Give system reference records stable codes plus locale-aware display labels. The partially translated seeds suggest that translating only templates will leave French in many selectors and reports.
4. Render activity and generated-operation descriptions from structured event type + parameters where feasible. Already stored French sentences will otherwise remain French after UI translations are fixed.
5. Separate display language from machine values: account numbers, identifiers, currency codes, template tokens and formula variables must not be passed through general prose translation.
6. Treat customer SMS and printed documents according to their own configured language policy, with templates for each supported language.

## Verification and remaining limits

The checklist below records page coverage. “No additional gap recorded” means none was identified in the inspected state; it is not a certification of every record, wizard step, modal or error condition.

The pass covered all discovered sidebar pages, their main text, exposed titles/placeholders/accessible labels, initial creation dialogs where available, and the default generated output of the six Accounting statements and eight Business statistics pages. It did not submit creation/edit forms or trigger financial, messaging, payroll, backup, restore, import, deletion or security changes. Later steps of required-field wizards, every row-action menu, all pagination pages, alternative report modes, date-picker/browser validation messages, sign-in/lock screens and role-restricted pages were not exhaustively exercised. The browser disconnected during an attempted additional Employee File dialog pass; the main Employee File findings above are confirmed, while those detail-dialog contents are not claimed as verified.

Suggested regression checks after fixes:

- Keep English selected while navigating through the complete checklist.
- Verify visible text and accessibility labels in both list and form states.
- Exercise empty, populated, error and success states with test data.
- Generate all report modes and check captions, totals and exported output.
- Verify French still works and identifiers/currency codes are unchanged.
- Check singular/plural counts, month/day abbreviations and number formatting.

## Page-by-page coverage checklist

All paths below were opened in English mode. Form coverage refers to the initial form state, unless otherwise noted. A page can inherit X01 or another shared issue even when no page-specific issue is listed.

### Transport — 51 pages

| Inspected | Page | Path | Findings / note |
| --- | --- | --- | --- |
| Yes | Dashboard | `/transport/` | T01 |
| Yes | Settings | `/transport/configuration/parametrage/` | T02–T03 |
| Yes | Bus layouts | `/transport/configuration/plans/` | No additional page-specific gap recorded |
| Yes | Stations | `/transport/configuration/stations/` | No additional page-specific gap recorded |
| Yes | Partners | `/transport/configuration/partenaires/` | No additional page-specific gap recorded |
| Yes | Vehicles | `/transport/configuration/vehicules/` | T04, T08 |
| Yes | Documents | `/transport/configuration/documents/` | T05 |
| Yes | Breakdowns | `/transport/configuration/pannes/` | No additional page-specific gap recorded |
| Yes | Crew | `/transport/configuration/personnels/` | Terminology review |
| Yes | Fare classes | `/transport/configuration/categories/` | No additional page-specific gap recorded |
| Yes | Parcel types | `/transport/configuration/natures/` | No additional page-specific gap recorded |
| Yes | Parcel and baggage types | `/transport/configuration/types/` | No additional page-specific gap recorded |
| Yes | Routes | `/transport/configuration/trajets/` | No additional page-specific gap recorded |
| Yes | Pricing | `/transport/configuration/tarifs/` | No additional page-specific gap recorded |
| Yes | Commissions | `/transport/configuration/commissions/` | T08 |
| Yes | Road fees | `/transport/configuration/frais-de-route/` | T08, T16 |
| Yes | Operation types | `/transport/configuration/types-operation/` | T16 |
| Yes | Scheduling | `/transport/voyages/planification/` | T06–T08 |
| Yes | Trips | `/transport/voyages/voyages/` | T07–T08 |
| Yes | Pre-departure check | `/transport/voyages/controle/` | No additional page-specific gap recorded |
| Yes | Ticket sales | `/transport/billetterie/vente/` | T09–T10 |
| Yes | Tickets | `/transport/billetterie/billets/` | T11 |
| Yes | Loyalty | `/transport/billetterie/fidelite/` | T12 |
| Yes | Baggage | `/transport/bagages/bagages/` | T13 |
| Yes | Baggage collection | `/transport/bagages/retrait/` | No additional page-specific gap recorded |
| Yes | Parcels | `/transport/colisage/colis/` | T14 |
| Yes | Shipment | `/transport/colisage/expedition/` | T15 |
| Yes | Receipt | `/transport/colisage/reception/` | No additional page-specific gap recorded |
| Yes | Delivery | `/transport/colisage/livraison/` | No additional page-specific gap recorded |
| Yes | My cash desk | `/transport/tresorerie/ma-caisse/` | Terminology review |
| Yes | Sales journals | `/transport/tresorerie/sessions/` | Terminology review |
| Yes | Explanation requests | `/transport/tresorerie/demandes/` | T01 |
| Yes | Operations | `/transport/tresorerie/operations/` | T16–T17 |
| Yes | Cash desks and banks | `/transport/tresorerie/caisses/` | No additional page-specific gap recorded |
| Yes | Banks | `/transport/tresorerie/banques/` | No additional page-specific gap recorded |
| Yes | SMS sending | `/transport/communication/envoi/` | T18–T19 |
| Yes | SMS history | `/transport/communication/historique/` | No additional page-specific gap recorded |
| Yes | Predefined SMS | `/transport/communication/modeles/` | T20 |
| Yes | Mailing lists | `/transport/communication/listes/` | No additional page-specific gap recorded |
| Yes | SMS account | `/transport/communication/compte/` | No additional page-specific gap recorded |
| Yes | Trips statistics | `/transport/statistique/voyages/` | T21 |
| Yes | Tickets statistics | `/transport/statistique/billets/` | T21 |
| Yes | Baggage statistics | `/transport/statistique/bagages/` | T21 |
| Yes | Parcels statistics | `/transport/statistique/colis/` | T21 |
| Yes | Revenue statistics | `/transport/statistique/recettes/` | T21, T22 |
| Yes | Expenses statistics | `/transport/statistique/depenses/` | T21 |
| Yes | Cash flow statistics | `/transport/statistique/flux/` | T21 |
| Yes | Sales journals statistics | `/transport/statistique/sessions/` | T21 |
| Yes | Summary statement | `/transport/statistique/recap/` | T21 |
| Yes | Financial analysis | `/transport/statistique/analyse/` | T21 |
| Yes | Tax statement | `/transport/statistique/fiscal/` | T21, T22 |

### Administration — 19 pages

| Inspected | Page | Path | Findings / note |
| --- | --- | --- | --- |
| Yes | Dashboard | `/administration/` | A01–A02, A08 |
| Yes | Settings | `/configuration/parametrage/` | A03–A06, A18 |
| Yes | Currencies | `/configuration/devises/` | X08 |
| Yes | Branches | `/configuration/agences/` | A18 |
| Yes | Document templates | `/configuration/modeles/` | A07; reference content |
| Yes | Profiles | `/securite/profils/` | Reference content |
| Yes | Users | `/securite/utilisateurs/` | A08 |
| Yes | Modules | `/securite/modules/` | X08; plural wording |
| Yes | Backups | `/securite/sauvegardes/` | A09 |
| Yes | Import / Export | `/securite/import-export/` | Reference content |
| Yes | Servers | `/messagerie/serveurs/` | No additional page-specific gap recorded |
| Yes | E-mail accounts | `/messagerie/comptes/` | No additional page-specific gap recorded |
| Yes | Triggers | `/surveillance/declencheurs/` | A10 |
| Yes | History | `/surveillance/historique/` | A02, A11 |
| Yes | Replication | `/surveillance/replication/` | A12 |
| Yes | My profile | `/moi/profil/` | A13–A14 |
| Yes | Messaging | `/moi/messagerie/` | A15 |
| Yes | Calendar | `/moi/calendrier/` | A16–A17 |
| Yes | Address book | `/moi/contacts/` | No additional page-specific gap recorded |

### HR & Payroll — 39 pages

| Inspected | Page | Path | Findings / note |
| --- | --- | --- | --- |
| Yes | Dashboard | `/rh/` | H01–H02, H05, A18 |
| Yes | Settings | `/rh/configuration/parametrage/` | No additional page-specific gap recorded |
| Yes | Departments | `/rh/configuration/departements/` | No additional page-specific gap recorded |
| Yes | Positions | `/rh/configuration/postes/` | H10 |
| Yes | Treasury | `/rh/configuration/tresorerie/` | No additional page-specific gap recorded |
| Yes | Grades | `/rh/configuration/grades/` | H03 |
| Yes | Salary grid | `/rh/configuration/grille/` | No additional page-specific gap recorded |
| Yes | Partners | `/rh/configuration/partenaires/` | Reference content; official names |
| Yes | Contract types | `/rh/configuration/types-contrat/` | H04 |
| Yes | Expense types | `/rh/configuration/types-depense/` | H05 |
| Yes | Salary bases | `/rh/configuration/assiettes/` | H06 |
| Yes | Salary benefits | `/rh/configuration/avantages/` | H07; wording review |
| Yes | Payroll deductions | `/rh/configuration/retenues/` | H06, H08, H11; wording review |
| Yes | Leaves of absence | `/rh/configuration/permissions/` | H09, H18 |
| Yes | Timetable | `/rh/configuration/emploi-du-temps/` | H10 |
| Yes | Scales | `/rh/configuration/baremes/` | H11 |
| Yes | Regulations | `/rh/configuration/reglementations/` | H11 |
| Yes | Staff | `/rh/personnel/` | A18 |
| Yes | Employee file | `/rh/dossier/` | H12–H14 |
| Yes | Employed staff | `/rh/personnel-employe/` | H03–H04, H15 |
| Yes | External staff | `/rh/personnel-exterieur/` | No additional page-specific gap recorded |
| Yes | Interns | `/rh/stagiaires/` | H16 |
| Yes | Leave | `/rh/conges/` | H17 |
| Yes | Absences | `/rh/absences/` | H09, H17 |
| Yes | Suspensions | `/rh/suspensions/` | H18 |
| Yes | Non-working days | `/rh/jours-non-ouvrables/` | H19 |
| Yes | Promotions | `/rh/promotions/` | H03, H10, H17, H20 |
| Yes | Transfers | `/rh/transferts/` | H10; wording review |
| Yes | Missions | `/rh/missions/` | H21 |
| Yes | Training | `/rh/formations/` | No additional page-specific gap recorded |
| Yes | Pay elements | `/paie/elements/` | H07, H22 |
| Yes | Loans / Advances | `/paie/prets/` | H23–H24 |
| Yes | Salaries | `/paie/salaires/` | No additional page-specific gap recorded |
| Yes | Payments | `/paie/paiements/` | H05, H25 |
| Yes | Attendance sheet | `/rh/rapports/presence/` | H04, H26 |
| Yes | Pay slip / Payroll ledger | `/rh/rapports/paie/` | H03, H26 |
| Yes | Expense sheet | `/rh/rapports/depenses/` | H05, H26–H27 |
| Yes | Staff list | `/rh/rapports/personnel/` | H26, H28 |
| Yes | E-filing | `/rh/rapports/dipe/` | H26, H29 |

### Accounting — 14 pages

| Inspected | Page | Path | Findings / note |
| --- | --- | --- | --- |
| Yes | Dashboard | `/comptabilite/` | C01–C03 |
| Yes | Settings | `/comptabilite/configurations/parametrage/` | C04 |
| Yes | Fiscal years | `/comptabilite/configurations/exercices/` | No additional page-specific gap recorded |
| Yes | Chart of accounts | `/comptabilite/configurations/plan/` | C05 |
| Yes | Entry templates | `/comptabilite/configurations/modeles/` | C06–C07 |
| Yes | Accounting journals | `/comptabilite/configurations/journaux/` | C07 |
| Yes | Operations | `/comptabilite/saisie/operations/` | C06–C08, C13 |
| Yes | Transactions | `/comptabilite/saisie/transactions/` | No additional page-specific gap recorded |
| Yes | Account statement | `/comptabilite/etats/releve/` | C05, C09–C11 |
| Yes | Journal | `/comptabilite/etats/journal/` | C05, C07, C09, C11 |
| Yes | General ledger | `/comptabilite/etats/grandlivre/` | C05, C09, C11 |
| Yes | Trial balance | `/comptabilite/etats/balance/` | C05, C09, C11 |
| Yes | Balance sheet | `/comptabilite/etats/bilan/` | C09, C12 |
| Yes | Income statement | `/comptabilite/etats/resultat/` | C09, C11 |

### Business — 50 pages

| Inspected | Page | Path | Findings / note |
| --- | --- | --- | --- |
| Yes | Dashboard | `/commerce/` | B01 |
| Yes | Settings | `/commerce/parametrage/` | B02 |
| Yes | Customers | `/commerce/partenaires/clients/` | B03 |
| Yes | Suppliers | `/commerce/partenaires/fournisseurs/` | B03 |
| Yes | Sales reps | `/commerce/partenaires/commerciaux/` | No additional page-specific gap recorded |
| Yes | Banks | `/commerce/tresorerie/banques/` | B04 |
| Yes | Cash desks | `/commerce/tresorerie/caisses/` | B04 |
| Yes | Families | `/commerce/articles/familles/` | B05 |
| Yes | Units | `/commerce/articles/unites/` | B06; wording review |
| Yes | Promotions and sales | `/commerce/articles/promotions/` | B07 |
| Yes | Items | `/commerce/articles/catalogue/` | B05–B06, B08–B09 |
| Yes | Packaging | `/commerce/articles/emballages/` | B05–B06 |
| Yes | Warehouses | `/commerce/stock/magasins/` | Stored warehouse name |
| Yes | Inventory | `/commerce/stock/inventaire/` | B10 |
| Yes | Deliveries and returns | `/commerce/stock/mouvements/` | Contextual empty-state copy |
| Yes | Stock history | `/commerce/stock/historique/` | B10 |
| Yes | Purchases — Price requests | `/commerce/achats/demande/` | No additional page-specific gap recorded |
| Yes | Purchases — Quote | `/commerce/achats/devis/` | B11; wording review |
| Yes | Purchases — Orders | `/commerce/achats/commande/` | B11; wording review |
| Yes | Purchases — Deliveries | `/commerce/achats/livraison/` | B11; wording review |
| Yes | Purchases — Returns | `/commerce/achats/retour/` | B11; wording review |
| Yes | Purchases — Invoices | `/commerce/achats/facture/` | B11–B12; wording review |
| Yes | Purchases — Credit notes | `/commerce/achats/avoir/` | B11; wording review |
| Yes | Sales — Price requests | `/commerce/ventes/demande/` | No additional page-specific gap recorded |
| Yes | Sales — Quote | `/commerce/ventes/devis/` | B11; wording review |
| Yes | Sales — Orders | `/commerce/ventes/commande/` | B11, B13; wording review |
| Yes | Sales — Deliveries | `/commerce/ventes/livraison/` | B11; wording review |
| Yes | Sales — Returns | `/commerce/ventes/retour/` | B11; wording review |
| Yes | Sales — Invoices | `/commerce/ventes/facture/` | B11–B12; wording review |
| Yes | Sales — Credit notes | `/commerce/ventes/avoir/` | B11; wording review |
| Yes | Subscription contracts | `/commerce/abonnements/contrats/` | B11; wording review |
| Yes | Temporary invoices | `/commerce/abonnements/temporaires/` | B11 |
| Yes | Final invoices | `/commerce/abonnements/definitives/` | B11–B12 |
| Yes | Point of sale | `/commerce/point-de-vente/` | B14–B18 |
| Yes | Expenses | `/commerce/od/depenses/` | B19–B21 |
| Yes | Revenue | `/commerce/od/recettes/` | B19–B21 |
| Yes | Transfers | `/commerce/od/transferts/` | B19, B21 |
| Yes | Customer operations | `/commerce/od/clients/` | B19, B21 |
| Yes | Supplier operations | `/commerce/od/fournisseurs/` | B19, B21 |
| Yes | Operation configuration | `/commerce/od/configuration/` | B20 |
| Yes | Customer payments | `/commerce/reglements/clients/` | B19 |
| Yes | Supplier payments | `/commerce/reglements/fournisseurs/` | B19 |
| Yes | Partners statistics | `/commerce/statistiques/partenaires/` | B22–B23, B27 |
| Yes | Treasury statistics | `/commerce/statistiques/tresorerie/` | B22, B24, B27 |
| Yes | Items statistics | `/commerce/statistiques/articles/` | B05, B09, B22 |
| Yes | Stock statistics | `/commerce/statistiques/stock/` | B22, B27 |
| Yes | Purchases statistics | `/commerce/statistiques/achats/` | B22, B25, B27 |
| Yes | Sales statistics | `/commerce/statistiques/ventes/` | B22, B26–B27 |
| Yes | Payments statistics | `/commerce/statistiques/reglements/` | B22, B27 |
| Yes | Miscellaneous operations statistics | `/commerce/statistiques/od/` | B22, B27 |

