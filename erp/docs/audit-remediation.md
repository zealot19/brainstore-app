# Project review and audit remediation

Started 2026-12-02. Statuses require code/test evidence; original reports are retained unchanged.

Subsequent authorized feature improvements are tracked in
[`app-improvements.md`](app-improvements.md) and the app-improvement plan. This
ledger and its source hashes describe the earlier audit checkpoint; the newer
verification results and deployment requirements are recorded separately.

## Working decisions

- Review and fix the current working files in place: the Git root is the parent Desktop, and much of this application is uncommitted. A clean worktree would omit the code the user asked to repair. Do not stage, commit, reset, or alter the live database.
- Existing capability gaps are evaluated against the supplied specifications. Do not invent financial or regulatory policy or mark unavailable external integrations as verified.
- Run tests against isolated test settings. Preserve actual business records, outbound messages, secrets and publisher files.

## Verification

Resumed 2026-12-02 from the saved audit plan. The baseline suite ran
against `config.settings.test` (in-memory SQLite and temporary file storage).
It collected 272 tests and had 17 failures. No live records have been changed.
All 17 failing behaviors have verified fixes. The expanded whole suite passed:
**294 passed in 669.12 seconds**, exit 0, using
`.venv/bin/python -m pytest --nomigrations --tb=short --durations=5`.
This includes 22 additional regression cases. The initial baseline exercised
migrations; the final run exercised current models without replaying migrations,
and the separate migration-drift check passed. Initial inventory: 512 source/configuration/test-support
files. File review statuses do not imply that every source file was manually read.

- `manage.py check --settings=config.settings.test`: no issues.
- `manage.py makemigrations --check --dry-run --settings=config.settings.test`: no changes detected.
- `node --check apps/ui/static/ui/ui.js`: passed.
- Python AST syntax check: 398 application/configuration/test-support files passed.
- Django template compilation: all 123 templates compiled.

### Findings confirmed during resumption

| Finding | Reproduction and work | Verification |
| --- | --- | --- |
| Invalid personal preferences persist and an invalid time zone breaks subsequent authenticated requests | All 12 new preference/calendar boundary cases failed before the fix (`apps/espace/tests/test_review_boundaries.py`). Validate preference choices before writing; tolerate an old invalid zone; bound calendar arithmetic. | All 46 shared-core, IAM, personal-space and request-security tests passed with migrations. |
| Stale Business payments can be cashed twice; a cancelled cheque can be remitted again; stale miscellaneous operations can post twice | All three behavioral regressions failed before the fix (`apps/business/tests/test_payment_replays.py`). Lock and reload current financial state before transitions; check deposit cancellation after locking. | All three replay regressions and the complete 294-test suite passed. |
| A corrupt XLSX import raises an uncaught `BadZipFile`; import defaults can set `company_id` | Existing regressions and the upload-path test observed failing. Convert workbook parsing failures to `BusinessError`, close workbooks, report upload failures on the import job, and restrict defaults to declared importable fields. | All seven import tests and boundary regressions passed (`--nomigrations`); standalone corrupt-workbook regression also passed. |
| Changing an invoice's customer bypasses the new customer's credit limit | Existing `test_changing_invoice_customer_checks_new_credit_limit` observed failing. Deduct the previous invoice total only when the customer remains the same. | Passed with the four related Business UI regressions. |
| Credit-note compensation hides eligible invoices; price ranges accept over-100% discounts and negative prices, or crash on NaN | Existing four UI regressions observed failing; show open invoices in the credit-note editor and validate range inputs before replacing stored ranges. | All five remaining Business regressions passed (`--nomigrations`, exit 0). |
| Stale payroll drafts can cancel validated payments; repeated invalidation raises an integrity error | Both new `apps/payroll/tests/test_payment_replays.py` cases observed failing. Lock/reload payments and enforce the existing DRAFT/VALIDATED transition states. | Both regressions passed in the related payroll run; its single uninstall failure was fixed and verified separately. |
| DIPE missing-CNPS warning remains French when followed by the employer number | Two singular/plural regressions observed failing against the complete rendered segment. Add complete-message catalog patterns preserving employer numbers. | Both regressions passed. |
| Uninstalling a company module disables the shared function catalogue | Existing uninstall isolation regression failed. Retain the shared catalogue; the existing per-company installed-module filter removes access for the uninstalling company. | All eight platform/uninstall tests passed. |
| Transport custom labels, receipts, tracking and customer history skip read permission checks | Four existing regressions failed before the fix. Check screen read permission before resolving/rendering the record. | All 56 Transport tests passed. |
| SMS counts understate GSM extension and UTF-16 text; empty text counts as one; sending overwrites a concurrent top-up | Existing regressions failed. Count encoded units, return zero for empty text, debit credit with an atomic database expression, and align the browser counter. | All 56 Transport tests passed. Four actual inline-script cases failed/passed as expected using Node; no provider calls were made. |
| Sanitization removes unknown-variable highlighting in document previews | Existing `test_syntax_error_and_versioning` failed. Permit the inert `mark` tag while retaining active-content filtering. | All four document/template/sanitization tests passed. |

### Independent review

A read-only reviewer examined the resumption's changes. No Critical issues were
reported. Both Important findings were reproduced with failing regressions and
fixed: order edits must check the full order exposure (orders are not in the
customer's posted balance), and malformed XLSX styles can raise `TypeError`.
Both new regressions passed after the fixes. Existing invoice contribution is
measured net of its advance; no partially paid invoice editing was enabled.

### Baseline failure inventory

- Business: changing invoice customer; credit-note compensation invoice list;
  price-range rate, negative fixed price and non-finite input (five cases).
- Documents: unknown-variable preview highlighting (one case).
- Imports: company override in defaults; corrupt workbook parsing (two cases).
- Platform: uninstall disables global function catalogue (one case).
- Transport: custom record preview read authorization (four cases).
- SMS: concurrent top-up lost during dispatch; empty/GSM-extension/UTF-16 segment
  counts (four cases).

### Verification limits and decisions

- The 118 English-audit rows contain 298 literal examples. Catalogue probes
  checked these; identifiers, historical text, CSS capitalization and context
  dependent terms require interpretation. These probes do not establish that
  every rendered page, script or existing business label is translated.
- Browser automation could not be started: the required JavaScript execution
  tool was absent after tool discovery. Responsive visual findings therefore
  remain pending browser verification; CSS inspection is not visual evidence.
- CSV/printed outputs follow the company's document-language setting, as the
  existing specification and language tests require. Interface language alone
  does not override this setting (E2E F8 is a policy clarification).
- Prefix account resolution (Accounting C-04) is documented behavior in the
  report itself, not proof of an incorrect posting. No new account-choice policy
  was introduced.
- External SMS/mail delivery, live multi-node synchronization, PostgreSQL
  contention behavior and professional confirmation of payroll account mapping
  are not established by isolated SQLite tests.
- Accounting capability gaps listed in the original report remain capability
  questions; they are not silently treated as implemented features.

Ruling: continue using the existing plan and this remediation ledger in place,
without creating a workspace at the parent Desktop Git root — the application
is largely uncommitted, and the saved plan explicitly requires preserving it.
Use `--nomigrations` for focused behavioral feedback where useful; retain the
migration-backed baseline and explicit migration consistency check. The tradeoff
is that isolated PostgreSQL contention is not covered, and existing uncommitted
work remains mixed with these changes rather than represented by a clean branch.

## Audit checklist

Status key: **Regression covered** means a named automated regression exists;
the complete 294-test suite passed, as recorded above. **Code checked** does not imply a
browser replay. **Catalogue checked** refers to the 298 literal probes and the
existing locale tests; rendered-page verification remains open. **Decision**
refers to the limits/decisions section above. Original reports are unchanged.

| Source | Finding | Status / evidence |
| --- | --- | --- |
| brainstore-qa-report.md:17 | ### BUG-01 — Trigger creation posts to an invalid URL | Regression covered — `apps/ui/tests/test_qa_regressions.py` |
| brainstore-qa-report.md:44 | ### BUG-02 — Saved drafts cannot be resumed through the visible interface | Regression covered — `apps/ui/tests/test_qa_regressions.py` |
| brainstore-qa-report.md:61 | ### BUG-03 — Editing a filtered currency resets the list while the URL retains the filter | Regression covered — `apps/ui/tests/test_qa_regressions.py` |
| brainstore-qa-report.md:79 | ### BUG-04 — Backup detail heading and body disagree by one hour | Regression covered — `apps/ui/tests/test_qa_regressions.py` |
| brainstore-qa-report.md:103 | ### BUG-05 — Validation messages mix English and French | Regression covered — `apps/ui/tests/test_qa_regressions.py` |
| brainstore-qa-report.md:118 | ### BUG-06 — Exchange rate is mandatory but lacks the required-field marker | Regression covered — `apps/ui/tests/test_qa_regressions.py` |
| brainstore-transport-qa-report.md:18 | ### TR-01 — Ticket actions return HTTP 500 when no cash session/account exists | Regression covered — `apps/transport/tests/test_qa_regressions.py` |
| brainstore-transport-qa-report.md:37 | ### TR-02 — Open-session register shows zero instead of the live theoretical balance | Regression covered — `apps/transport/tests/test_qa_regressions.py` |
| brainstore-transport-qa-report.md:61 | ### TR-03 — Essential parcel-delivery fields have no accessible names | Regression covered — `apps/transport/tests/test_qa_regressions.py` |
| brainstore-transport-qa-report.md:78 | ### TR-04 — Conditional required fields are not disclosed before submission | Regression covered — `apps/transport/tests/test_qa_regressions.py` |
| brainstore-transport-qa-report.md:100 | ### TR-05 — Failed form fetch leaves an indefinite “Chargement…” state | Code checked — fetch timeout/retry in `ui.js`; browser replay open |
| brainstore-accounting-qa-report.md:18 | ### ACC-01 — Dashboard includes future postings despite an earlier stated cutoff | Regression covered — `apps/accounting/tests/test_accounting.py` |
| brainstore-accounting-qa-report.md:53 | ### ACC-02 — Mobile entry footer clips “Enregistrer et valider” | Code checked — mobile footer CSS; viewport verification open |
| brainstore-accounting-qa-report.md:86 | ### C-01 — Treasury total and its breakdown use unclear semantics | Regression covered — `apps/accounting/tests/test_accounting.py` |
| brainstore-accounting-qa-report.md:94 | ### C-02 — Negative debit/credit input silently becomes positive | Regression covered — `apps/accounting/tests/test_accounting.py` |
| brainstore-accounting-qa-report.md:100 | ### C-03 — Future-year closing preview lacks chronology warnings | Regression covered — `apps/accounting/tests/test_accounting.py` |
| brainstore-accounting-qa-report.md:106 | ### C-04 — Prefix account lookup needs careful confirmation | Decision — documented prefix resolution retained |
| english-translation-audit.md:36 |  /  X01  /  P3  /  Shared sidebar collapse control  /  Tooltip `Réduire la barre latérale` while the accessible label is English  /  `Collapse the sidebar`; translate title and accessible label consistently.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:37 |  /  X02  /  P2  /  Accounting financial statements (6 pages) and Business statistics (8 pages), before Generate  /  `Aucun état généré` / `Choisissez les paramètres puis « Générer ».`  /  `No report generated` / `Choose the settings, then select “Generate”.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:38 |  /  X03  /  P2  /  All 11 Transport statistics pages  /  `Du`, `Au`; report caption `du … au …`  /  `From`, `To`; `from … to …`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:39 |  /  X04  /  P2  /  HR reports  /  Filter defaults such as `Branch : tous`, `Status : tous`, `Scheme : tous`  /  `Branch: All`, `Status: All`, `Scheme: All`; apply to every selector.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:40 |  /  X05  /  P2  /  HR reports  /  `Printed on … par admin`  /  `Printed on … by admin`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:41 |  /  X06  /  P2  /  Generated Accounting and Business reports, HR Expense sheet  /  Date captions `du … au …`; Business Stock uses `au …`  /  `from … to …` and `as at …`. Company names in the same caption are separate stored data.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:42 |  /  X07  /  P2  /  List-summary footers across Payroll, Accounting and Business  /  `Montant (page)`, `Reste (page)`, `Solde (page)`, etc.  /  Localise the summary component's metric labels; see module-specific rows.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:43 |  /  X08  /  P3  /  English-mode numeric displays  /  Examples include `2,5`, `4,2 %`, `20,0 %`, and French-style grouped amounts  /  Review against the intended English regional number format. This is a locale-consistency issue, not proof of a missing string translation. Preserve a user-selected regional format if intentional.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:49 |  /  A01  /  P2 UI  /  `/administration/` disk and maintenance metrics  /  `0 % de 1000 Mo`, `0,1Mo`, `0,0 Mo`  /  `0% of 1000 MB`, `0.1 MB`, `0.0 MB`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:50 |  /  A02  /  P2 Historical text  /  `/administration/` Recent activity; `/surveillance/historique/`  /  `Privilèges modifiés`, `Journal QAJ fermé`, `Lignes du modèle QAMOD modifiées (2)`, `pièce`, `Contre-passation de …`  /  `Permissions changed`, `Journal QAJ closed`, `Template QAMOD lines changed (2)`, `document`, `Reversal of …`. Existing event descriptions may need structured rendering or a deliberate migration.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:51 |  /  A03  /  P2 UI  /  `/configuration/parametrage/` logo  /  `Logo actuel : …`  /  `Current logo: …`. Keep the filename unchanged.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:52 |  /  A04  /  P1 UI  /  Same page, Regionalisation  /  `Factures, bulletins, reçus, tickets et états imprimés sont édités dans cette langue, quelle que soit la langue d'interface de l'utilisateur.`  /  `Invoices, payslips, receipts, tickets and printed reports use this language, regardless of the user's interface language.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:53 |  /  A05  /  P2 UI  /  Same page, Replication server  /  `Identifie ce site auprès du serveur central. Les échanges se pilotent dans Surveillance › Réplication.`  /  `Identifies this site to the central server. Manage exchanges in Monitoring › Replication.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:54 |  /  A06  /  P2 UI  /  Same page, history  /  `HISTORIQUE DES ENREGISTREMENTS`, `Version enregistrée`  /  `SAVE HISTORY`, `Saved version`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:55 |  /  A07  /  P2 UI / enum  /  `/configuration/modeles/`, list and New form  /  Document type `ENTETE` alongside `FOOTER`  /  Display `HEADER` / `Header`; preserve the internal enum value.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:56 |  /  A08  /  P3 UI  /  `/securite/utilisateurs/` New; dashboard New user  /  Title option `M.` alongside `Mrs`  /  `Mr`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:57 |  /  A09  /  P3 UI  /  `/securite/sauvegardes/`  /  Size `0,1 Mo`  /  `0.1 MB` under the intended English number locale.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:58 |  /  A10  /  P2 UI  /  `/surveillance/declencheurs/` New  /  Default message `{utilisateur} a exécuté {fonction} sur {action} #{id}`  /  `{utilisateur} executed {fonction} on {action} #{id}`. Keep token names intact.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:59 |  /  A11  /  P3 UI  /  `/surveillance/historique/` date-control accessible labels  /  `Du`, `Au`  /  `From`, `To`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:60 |  /  A12  /  P2 UI  /  `/surveillance/replication/` Progress  /  `Ce site est le serveur central : ce sont les agences qui envoient et reçoivent.`  /  `This site is the central server; branches send and receive data.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:61 |  /  A13  /  P2 UI  /  `/moi/profil/` time-zone option  /  `Celui de la société (Africa/Douala)`  /  `Company time zone (Africa/Douala)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:62 |  /  A14  /  P3 UI  /  Same page, signature field accessible label  /  `Signature e-mail`  /  `E-mail signature`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:63 |  /  A15  /  P1 UI  /  `/moi/messagerie/` empty states  /  `Dossier vide`, `Aucun compte e-mail relié à votre utilisateur.`, `Aucun message sélectionné`  /  `Folder empty`, `No e-mail account is linked to your user account.`, `No message selected`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:64 |  /  A16  /  P2 UI  /  `/moi/calendrier/` grid and pending tasks  /  `Mar` for Tuesday; `Rien en attente`  /  `Tue`; `Nothing pending`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:65 |  /  A17  /  P2 UI  /  Calendar → New task  /  `Partir d'une tâche prédéfinie`, `Titre *`, `Très basse`, `Enregistrer comme tâche prédéfinie`  /  `Start from a predefined task`, `Title *`, `Very low`, `Save as a predefined task`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:66 |  /  A18  /  P3 UI  /  Country selectors in Settings, Branches and HR Staff  /  `RCA`  /  `Central African Republic` (or `CAR` if abbreviations are intentional).  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:74 |  /  T01  /  P2 UI / generated text  /  `/transport/` To process  /  `Explication attendue · …`, `Manquant de caisse de … XAF`  /  `Explanation required · …`, `Cash shortage of … XAF`. The shortage subject also appears in Explanation requests; review stored versus newly generated text.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:75 |  /  T02  /  P2 UI  /  `/transport/configuration/parametrage/` introduction  /  `numérotation de l'agence SIEGE`  /  `numbering for branch SIEGE`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:76 |  /  T03  /  P1 UI  /  Same page, Parcel and baggage pricing guidance  /  `Price proposé = minimum du type + kg supplémentaires + part de la valeur, × coefficient au-delà du seuil de distance, arrondi à 500 et borné par le type.`  /  `Suggested price = the type's minimum charge + additional kilograms + a share of declared value, multiplied by the coefficient beyond the distance threshold, rounded to the nearest 500 and constrained by the type's limits.` Confirm the exact rounding rule with implementation before finalising this wording.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:77 |  /  T04  /  P2 UI  /  `/transport/configuration/vehicules/` Documents column  /  `4 à jour`  /  `4 up to date`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:78 |  /  T05  /  P2 UI  /  `/transport/configuration/documents/` status  /  `Valide`  /  `Valid`. Record references containing French are separate data.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:79 |  /  T06  /  P2 UI  /  `/transport/voyages/planification/` table heading  /  `Horaire`  /  `Schedule` or `Time`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:80 |  /  T07  /  P2 UI  /  Scheduling and Trips → New → Staff  /  Driver option includes `(Chauffeur)`  /  `(Driver)`; translate the displayed position label.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:81 |  /  T08  /  P3 UI  /  Layout selectors in Vehicles, Commissions, Road fees, Scheduling and Trips forms  /  `QA Test Bus Plan (7 places)`  /  `QA Test Bus Plan (7 seats)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:82 |  /  T09  /  P1 UI  /  `/transport/billetterie/vente/` no-departure message  /  `Pas de voyage Classique ce jour-là sur ce trajet.`  /  `No Standard trip on this route on that date.` Use the actual translated class name dynamically.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:83 |  /  T10  /  P2 UI  /  Ticket sales → payment/session area  /  `Session SESS002/26 ouverte`  /  `Session SESS002/26 open`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:84 |  /  T11  /  P2 UI  /  `/transport/billetterie/billets/` table  /  `N° billet`  /  `Ticket no.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:85 |  /  T12  /  P2 UI  /  `/transport/billetterie/fidelite/` table  /  `Dernier cadeau`  /  `Last gift` or `Last reward`, consistent with programme terminology.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:86 |  /  T13  /  P3 UI  /  `/transport/bagages/bagages/` table  /  `N° ticket`, `Nb`  /  `Baggage tag no.` (confirm intended identifier), `Qty`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:87 |  /  T14  /  P2 UI  /  `/transport/colisage/colis/` table  /  `N° colis`, `Saisi le`  /  `Parcel no.`, `Recorded on`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:88 |  /  T15  /  P2 UI  /  `/transport/colisage/expedition/`  /  `Chargés sur SIEGE0001/26 · 0`  /  `Loaded onto SIEGE0001/26 · 0`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:89 |  /  T16  /  P2 Reference data  /  Operation types list, Road fees New, Treasury Operations New  /  `Remboursement réservation`, `Autres frais de route`, `Péage`, `Rabatteur`, `Ration équipage`  /  `Reservation refund`, `Other road fees`, `Toll`, `Passenger recruiter` (confirm local business term), `Crew meals`. Use locale-aware labels for system records.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:90 |  /  T17  /  P2 UI / reference data  /  `/transport/tresorerie/operations/`  /  Group `Paie et personnel`; labels `Contre-passation …`, `Prêts / avances sur salaire …`  /  `Payroll and staff`; `Reversal …`; `Loans / salary advances …`. Distinguish group labels from stored historic operation descriptions.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:91 |  /  T18  /  P2 UI  /  `/transport/communication/envoi/` message counter  /  `0 caractère(s) · 1 SMS`  /  `0 characters · 1 SMS`; use pluralisation.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:92 |  /  T19  /  P2 UI  /  Same page, contact-entry placeholder  /  `Un contact par ligne : Nom ; téléphone`  /  `One contact per line: Name; phone`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:93 |  /  T20  /  P2 Customer-facing reference content  /  `/transport/communication/modeles/`  /  Six built-in SMS message bodies remain French (`Bonjour … votre bagage …`, `votre colis …`, `votre billet …`, cancellation, parcel availability, delay)  /  Provide message templates by recipient/document language. Interface language alone should not silently change the language sent to customers. Preserve all substitution tokens.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:94 |  /  T21  /  P2 UI  /  All 11 `/transport/statistique/…/` pages  /  `Du`, `Au`, `du … au …`  /  `From`, `To`, `from … to …` (X03).  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:95 |  /  T22  /  P2 UI  /  Statistics Revenue and Tax statement  /  Origin/nature `Billet`  /  `Ticket`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:96 |  /  T23  /  P3 UI  /  Transport sidebar and statistics section  /  `Statistic` / `STATISTIC`  /  `Statistics` / `STATISTICS`. This is English terminology quality rather than untranslated French.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:108 |  /  H01  /  P2 UI  /  `/rh/` dashboard introduction  /  `paie de November 2026 en préparation`  /  `November 2026 payroll in preparation`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:109 |  /  H02  /  P3 UI  /  Same page, payroll-cost chart  /  Two consecutive months show `Jun`, `Jun`  /  Verify the June/July label mapping; expected `Jun`, `Jul`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:110 |  /  H03  /  P2 Reference data  /  Grades list and selectors in contracts/promotions/reports  /  `Apprentis`, `Manœuvres`, `Ouvriers`, `Ouvriers qualifiés`, `Agents de maîtrise`, `Techniciens`, `Cadres moyens`, `Cadres supérieurs 1/2/3`  /  `Apprentices`, `Labourers`, `Workers`, `Skilled workers`, `Supervisors`, `Technicians`, `Middle managers`, `Senior managers 1/2/3`; confirm collective-agreement terminology.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:111 |  /  H04  /  P2 Reference data  /  Contract types and their selectors  /  `Contrat à durée déterminée`, `Contrat à durée indéterminée`, `Travail occasionnel`, `Travail saisonnier`, `Travail temporaire`  /  `Fixed-term contract`, `Permanent contract`, `Casual work`, `Seasonal work`, `Temporary work`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:112 |  /  H05  /  P2 Reference data  /  Expense types, dashboard Latest payments, Payments form/list, Expense sheet  /  `Cotisations CNPS`, `Frais de formation du personnel`, `Impôts et taxes sur salaires`, `Indemnités de fin de contrat`, `Prêts / avances sur salaire`, `Rémunération des salaires`  /  `CNPS contributions`, `Staff training costs`, `Payroll taxes`, `End-of-contract benefits`, `Loans / salary advances`, `Salary payments`. Expense types explicitly mark these as `System`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:113 |  /  H06  /  P2 Reference data  /  Salary bases and deduction selectors  /  `Base cotisable CNPS`, `Base allocation congé`, `Base imposable IRPP`, `Base indemnité de retraite`  /  `CNPS contribution base`, `Leave allowance base`, `IRPP taxable base`, `Retirement benefit base`. Keep base codes unchanged.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:114 |  /  H07  /  P2 Reference data  /  Salary benefits and Pay elements  /  `Prime d'ancienneté`, `Prime d'assiduité`, `Prime de caisse`, `Prime d'outillage`, `Prime de risque`, `Prime de rendement`, `Indemnité de transport`, `Indemnité de logement`, `Avantage véhicule`, `Allocation 13e months`  /  `Seniority bonus`, `Attendance bonus`, `Cash-handling allowance`, `Tool allowance`, `Risk allowance`, `Performance bonus`, `Transport allowance`, `Housing allowance`, `Company vehicle benefit`, `13th-month allowance`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:115 |  /  H08  /  P2 Reference data  /  Payroll deductions  /  `CNPS — Pension vieillesse (PVID)`, `CNPS — Prestations familiales`, `CNPS — Accidents du travail (groupe A)`, `Impôt sur le revenu des personnes physiques`, `Centimes additionnels communaux (10 % IRPP)`, `Crédit foncier`, `Fonds national de l'emploi`, `Redevance audiovisuelle`, `Taxe de développement local`, `Mutuelle solidarité`  /  Add accurate English display names while preserving recognised statutory acronyms and official references. For example `CNPS — Old-age pension (PVID)`, `CNPS — Family benefits`, `Personal income tax`, `Local development tax`. Validate statutory terminology before release.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:116 |  /  H09  /  P2 Reference data  /  Leaves of absence; Absences form  /  `Décès conjoint / enfant`, `Déménagement`, `Mariage de l'employé`, `Naissance d'un enfant`; suffix `(5 j)`  /  `Death of spouse / child`, `Moving home`, `Employee's marriage`, `Birth of a child`; `(5 days)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:117 |  /  H10  /  P2 Reference data  /  Timetable, Positions and Transfers/Promotions selectors  /  `Roulement chauffeurs`  /  `Driver shifts`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:118 |  /  H11  /  P2 Reference data  /  Scales; deduction/regulation selectors  /  `Majoration congé annuel (jours par ancienneté)`, `Indemnité de licenciement (% par année d'ancienneté)`, `Impôt sur le revenu des personnes physiques (annuel)`, `Redevance audiovisuelle (mensuel, montant fixe)`, `Taxe de développement local (mensuel, montant fixe)`  /  `Additional annual leave (days by length of service)`, `Severance pay (% per year of service)`, `Personal income tax (annual)`, `Audiovisual levy (monthly, fixed amount)`, `Local development tax (monthly, fixed amount)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:119 |  /  H12  /  P1 UI  /  `/rh/dossier/` Employee File controls  /  `Changer de salarié…`, accessible label `Changer de salarié`, tabs/buttons `Expériences`, `Études`, `Enfants`  /  `Change employee…`, `Change employee`, `Experience`, `Education`, `Children`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:120 |  /  H13  /  P1 UI  /  Same page, identity  /  `Né(e) le`, `à`, `ans`, `statut civil`, `enfant(s)`, `non renseigné`, `À prévenir`; country displays `Cameroun`  /  `Born on`, `in`, `years`, `marital status`, `child/children`, `Not provided`, `Emergency contact`; `Cameroon` when localised as a country label.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:121 |  /  H14  /  P1 UI  /  Same page, contract summaries  /  `Embauche · début`, `Grade · catégorie`, `non catégorisé`, `Congé`, `Droit … j · pris … j · solde … j`, `Prêts en cours`, `Dernier bulletin`, `(simulé)`, `Contrats successifs`  /  `Hire date · start`, `Grade · category`, `Uncategorised`, `Leave`, `Entitlement … days · taken … days · balance … days`, `Outstanding loans`, `Latest payslip`, `(simulated)`, `Contract history`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:122 |  /  H15  /  P2 UI  /  `/rh/personnel-employe/` New contract summary  /  `Brut mensuel estimé 0`, `Minimum catégoriel 0`  /  `Estimated monthly gross 0`, `Category minimum 0`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:123 |  /  H16  /  P2 UI  /  `/rh/stagiaires/` table  /  `Diplôme`  /  `Qualification` or `Diploma`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:124 |  /  H17  /  P2 UI  /  Leave, Absences and Promotions New forms  /  `Choisissez une personne`  /  `Choose a person` or consistently `Select an employee`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:125 |  /  H18  /  P3 UI  /  Leaves of absence and Suspensions forms  /  Unit suffix `j`  /  `days` (or `d` if consistently defined).  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:126 |  /  H19  /  P2 Reference data  /  Non-working days  /  `Noël`, `Assomption`, `Fête nationale`, `Fête du Travail`, `Fête de la Jeunesse`, `Jour de l'An`  /  `Christmas`, `Assumption`, `National Day`, `Labour Day`, `Youth Day`, `New Year's Day` for system holiday labels; preserve custom user-entered reasons.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:127 |  /  H20  /  P2 UI  /  `/rh/promotions/` table  /  `Nouveau poste`, `Salaire`  /  `New position`, `Salary`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:128 |  /  H21  /  P2 UI  /  `/rh/missions/` table  /  `Lieu`  /  `Location`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:129 |  /  H22  /  P2 UI  /  `/paie/elements/` assigned element control  /  `retirer`  /  `Remove`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:130 |  /  H23  /  P2 UI  /  `/paie/prets/` table and totals  /  `Intérêt`, `Mensualité`, `Montant (page)`, `Mensualité (page)`, `Reste (page)`  /  `Interest`, `Monthly instalment`, `Amount (page)`, `Monthly instalments (page)`, `Remaining balance (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:131 |  /  H24  /  P2 UI  /  Loans / Advances → New helper  /  `Saisissez la personne et le montant`  /  `Select a person and enter the amount`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:132 |  /  H25  /  P2 UI  /  `/paie/paiements/` footer  /  `Montant (page)`  /  `Amount (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:133 |  /  H26  /  P2 UI  /  All five HR reports  /  `… : tous`, `Printed on … par admin`  /  Translate as X04 and X05.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:134 |  /  H27  /  P2 UI  /  Expense sheet  /  `Du`, `Au`, `du … au …`, `Sous-total …`  /  `From`, `To`, `from … to …`, `Subtotal …`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:135 |  /  H28  /  P2 UI / classification  /  Staff list, intern row  /  `Stagiaire`  /  `Intern`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:136 |  /  H29  /  P1 UI  /  E-filing  /  `⚠ manquant`; `1 salarié(s) sans n° CNPS : à compléter avant dépôt. Employeur CNPS —`  /  `⚠ Missing`; `1 employee is missing a CNPS number. Complete it before filing. Employer CNPS no.: —`. Use singular/plural messages.  /  | Regression covered — complete DIPE warning, singular/plural |
| english-translation-audit.md:149 |  /  C01  /  P1 UI  /  `/comptabilite/` dashboard introduction  /  `(1 postérieure(s) non comprise(s))`, `résultat provisoire bénéficiaire de … XAF`  /  `(1 later entry excluded)`, `provisional profit of … XAF`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:150 |  /  C02  /  P2 UI  /  Same page, Treasury KPI  /  `dont découverts … XAF`  /  `including overdrafts of … XAF`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:151 |  /  C03  /  P1 UI  /  Same page, To process  /  `2 écriture(s) à valider`, `Brouillons de l'exercice 2026`, `Compte de trésorerie créditeur`, `Découvert de … (classé en trésorerie-passif au bilan)`, `1 écriture(s) datée(s) après le …`, `Validées mais postérieures à l'arrêté : non comprises dans ce tableau de bord`  /  `2 entries awaiting validation`, `Fiscal year 2026 drafts`, `Treasury account with a credit balance`, `Overdraft of … (classified as a cash liability on the balance sheet)`, `1 entry dated after …`, `Validated entries dated after the reporting cut-off are excluded from this dashboard`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:152 |  /  C04  /  P2 UI  /  Settings → Numbering  /  `%n = numéro séquentiel complété à la taille, %Y = année sur 4 chiffres, %y %m %d %H %M %S = date et heure. Exemple : 00377/2026. Le dernier numéro porte sur l'exercice courant.`  /  `%n = sequence number padded to the specified length; %Y = four-digit year; %y %m %d %H %M %S = date and time. Example: 00377/2026. The last number applies to the current fiscal year.` Preserve format tokens.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:153 |  /  C05  /  P2 Reference data  /  Chart of accounts, reports and account selectors  /  Examples: `Comptes de ressources durables`, `Capital souscrit, appelé, versé, non amorti`, `Compte de l'exploitant`, `Réserve légale`, `Réserves statutaires ou contractuelles`, `Autres réserves`, `Caisse siège social`, `Fournitures non stockables — eau`  /  Provide English titles for standard SYSCOHADA accounts; preserve account numbers and user-defined account titles. This affects more than the first list page.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:154 |  /  C06  /  P2 Reference data  /  Entry templates and New entry selector  /  `Achat de carburant`, `Facture fournisseur (services)`, `Affectation du result`, `Dotation aux amortissements`, `Liquidation de TVA mensuelle`, `Collection client`, `Règlement fournisseur`, `Versement caisse → banque`  /  `Fuel purchase`, `Supplier invoice (services)`, `Profit appropriation`, `Depreciation charge`, `Monthly VAT settlement`, `Customer receipt`, `Supplier payment`, `Cash deposit to bank`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:155 |  /  C07  /  P2 Reference data  /  Journals, Operations filters, statement filters, New entry  /  `Recettes G-Booking`, `Salaires (G-HR & Payroll)`, `Ventes et prestations`  /  `G-Booking revenue`, `Salaries (G-HR & Payroll)`, `Sales and services`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:156 |  /  C08  /  P2 UI / historical text  /  Operations  /  Footer `Montant (page)`; reversal description `Contre-passation de …`  /  `Amount (page)`; `Reversal of …`. Review existing stored reversal labels separately.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:157 |  /  C09  /  P2 UI  /  All six Financial statements, initial state  /  `Aucun état généré`, `Choisissez les paramètres puis « Générer ».`  /  See X02.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:158 |  /  C10  /  P2 UI  /  Generated Account statement  /  `SOLDE ANTÉRIEUR`, `SOLDE FINAL`, `Solde antérieur`, `Total des mouvements`  /  `OPENING BALANCE`, `CLOSING BALANCE`, `Opening balance`, `Total movements`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:159 |  /  C11  /  P2 UI  /  Generated Account statement, Journal, General ledger, Trial balance and Income statement  /  `du … au …`  /  `from … to …`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:160 |  /  C12  /  P1 mistranslation  /  Generated Balance sheet  /  Assets section and column labelled `Active` / `ACTIVE`  /  `Assets` / `ASSETS`. `Actif` is being translated with the wrong accounting meaning.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:161 |  /  C13  /  P2 mistranslation  /  Operations → New entry  /  Balancing action labelled `Trial balance Alt E`  /  Likely `Balance entry` / `Balance`; confirm action behaviour before final wording. A trial balance is a financial statement, not the action of balancing entry lines.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:167 |  /  B01  /  P2 UI  /  `/commerce/` dashboard  /  `Chiffre d'affaires … XAF`, `Aucune facture échue`  /  `Revenue … XAF`, `No overdue invoices`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:168 |  /  B02  /  P2 accessibility  /  Settings → numbering controls  /  `Génération Client`, `Taille Client`, `Dernier numéro Client`, equivalent French names for supplier, sales rep, bank, cash desk, item, packaging, warehouse, documents and treasury entries  /  Translate the complete accessible names, e.g. `Customer generation mode`, `Customer number length`, `Last customer number`. Translating only visible headings is insufficient.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:169 |  /  B03  /  P2 UI  /  Customers / Suppliers totals  /  `Créances (page)`, `Dettes (page)`  /  `Receivables (page)`, `Payables (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:170 |  /  B04  /  P2 UI  /  Banks / Cash desks totals  /  `Solde (page)`  /  `Balance (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:171 |  /  B05  /  P2 Reference data  /  Families list and item/packaging/statistics selectors  /  `Location de véhicules`, `Lubrifiants et fluides`, `Pièces détachées`, `Pneumatiques`, `Recettes réservations, bagages et colis`, `Réparation et maintenance`, `Services de transport`  /  `Vehicle rental`, `Lubricants and fluids`, `Spare parts`, `Tyres`, `Reservation, baggage and parcel revenue`, `Repairs and maintenance`, `Transport services`, for system defaults.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:172 |  /  B06  /  P3 Reference data  /  Units list and selectors  /  `Fût`, `Kilomètre`  /  `Drum`, `Kilometre`. `Kilogramme` and `Litre` are valid British English spellings.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:173 |  /  B07  /  P1 mistranslation  /  Promotions and sales  /  List filter `Balance`; New form type `Trial balance`  /  Use `Sale` / `Clearance sale` for the sale/markdown concept; the exact label should match the source enum.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:174 |  /  B08  /  P2 UI  /  Items list and New item  /  `Valeur stock (page)`, `Marge unitaire 0 XAF`  /  `Stock value (page)`, `Unit margin 0 XAF`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:175 |  /  B09  /  P2 Reference data  /  Items and generated Item list  /  `Recettes de bagages`, `Recettes de messagerie (colis)`, `Recettes de billetterie`  /  `Baggage revenue`, `Parcel revenue`, `Ticket revenue` for the built-in service items.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:176 |  /  B10  /  P2 UI  /  Inventory / Stock history totals  /  `Valeur (page)`, `Marge (page)`  /  `Value (page)`, `Margin (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:177 |  /  B11  /  P2 UI  /  Purchase and Sales Quote, Orders, Deliveries, Returns, Invoices, Credit notes; Subscription lists  /  `Montant TTC (page)`  /  `Amount incl. tax (page)`. Price-request lists do not show this total.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:178 |  /  B12  /  P2 UI  /  Purchase/Sales Invoices and Final subscription invoices  /  `Reste dû (page)`  /  `Amount due (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:179 |  /  B13  /  P1 mistranslation  /  Sales → Orders → New order  /  Heading `Purchase order`  /  `Sales order`. The same heading is appropriate in Purchases, but not in Sales.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:180 |  /  B14  /  P2 UI  /  Point of Sale  /  `Caisse QACASH · …`  /  `Cash desk QACASH · …`. Keep the stored cash-desk description unchanged.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:181 |  /  B15  /  P1 UI  /  Point of Sale, item area  /  `Aucun article vendable : créez vos articles avec un prix de vente.`  /  `No items available for sale. Create items with a selling price.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:182 |  /  B16  /  P1 UI  /  Point of Sale, basket  /  `0 ligne(s)`, `Panier vide`, `Touchez un article pour l'ajouter.`  /  `0 lines`, `Basket empty`, `Select an item to add it.`  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:183 |  /  B17  /  P1 UI  /  Point of Sale, payment/tax summary  /  `HT 0 · TVA 0`, `Montant perçu`  /  `Excl. tax 0 · VAT 0`, `Amount received`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:184 |  /  B18  /  P2 UI  /  Point of Sale, today's sales  /  `Aucune vente aujourd'hui`  /  `No sales today`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:185 |  /  B19  /  P2 UI  /  All five miscellaneous-operation lists and both payment lists  /  `Montant (page)`  /  `Amount (page)`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:186 |  /  B20  /  P2 Reference data  /  Operation configuration and expense/revenue forms  /  `Lavage`, `Facture électricité`, `Fournitures d'entretien`, `Fournitures de bureau`, `Location de bâtiment`, `Sous-traitance générale`, `Travaux, matériels et équipements`, `Études et prestations de service reçues`, plus French receipt types  /  Examples: `Vehicle washing`, `Electricity bill`, `Cleaning supplies`, `Office supplies`, `Building rental`, `General subcontracting`, `Works, materials and equipment`, `Studies and services received`. Add locale-aware names for the seeded operation types.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:187 |  /  B21  /  P1 enum corruption / mistranslation  /  New miscellaneous-operation forms → Currency  /  Options include `XAF`, `USD`, **`HEADER`**, `GBP`  /  Investigate `HEADER`; it is not an ISO currency code and likely reflects an over-broad translation of `EUR`. Confirm the underlying value and display the actual currency code unchanged. Do not infer the stored value solely from this label.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:188 |  /  B22  /  P2 UI  /  All eight Business statistics pages, initial state  /  French empty-state messages  /  See X02.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:189 |  /  B23  /  P2 UI  /  Generated Partners default report  /  `Balance clients`  /  `Customer balances`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:190 |  /  B24  /  P2 UI  /  Generated Treasury  /  `SOLDE FINAL`; generated row `Encaissements billetterie, bagages et colis`  /  `CLOSING BALANCE`; `Ticket, baggage and parcel receipts`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:191 |  /  B25  /  P2 UI  /  Generated Purchases  /  `État des achats par fournisseur`, KPI/table `HT`  /  `Purchases by supplier`, `Excl. tax`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:192 |  /  B26  /  P2 UI  /  Generated Sales  /  `État des ventes par client`, KPI/table `HT`  /  `Sales by customer`, `Excl. tax`.  /  | Catalogue checked; rendered-page verification open |
| english-translation-audit.md:193 |  /  B27  /  P2 UI  /  Generated reports  /  French date captions; Stock `au …`  /  See X06.  /  | Catalogue checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:29 | [HIGH] F1 – Parcels > New parcel: weak validation | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:37 | [HIGH] F2 – HR > Leave: negative days and allowance accepted | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:42 | [HIGH] F3 – G-Business > Sales invoice: negative rebate and old date accepted | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:49 | [MED] F4 – G-Business > Sales invoice: misleading error for discount > 100% | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:53 | [MED] F5 – HR > Payroll > Salaries: huge icon in the warning banner | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:57 | [MED] F6 – Transport > Treasury > Operations: Edit offered on validated operations | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:62 | [MED] F7 – Global search (⌘K) only matches French words | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:67 | [MED] F8 – CSV exports ignore the interface language | Decision — CSV follows company document language |
| Brainstore_E2E_Test_Report_2026-12-01.txt:73 | [LOW] F9 – /paie/salaires/lot/<id>/ returns 404 when opened directly | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:77 | [LOW] F10 – Accounting > Operations: content clipped at 1342 px width | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:81 | [LOW] F11 – Payslip number format ignores the language | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:84 | [LOW] F12 – Payslip cumulative figures (check intent) | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:89 | [LOW] F13 – Number formats mixed on the same screen (EN) | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:93 | [LOW] F14 – Communication > SMS sending: an empty message counts as 1 SMS ("0 caractère(s) · 1 SMS"). | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:95 | [LOW] F15 – Ticket sales: the "Day after tomorrow" chip is clipped. A price (5,000 XAF) shows before a | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:98 | [LOW] F16 – Admin dashboard: "Disk space 0.1 Mo" uses the French unit in EN, next to "0% of 1000 MB". | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:100 | [LOW] F17 – G-Business dashboard: the "Taxes and duties" table is clipped ("Purcha…") at 1342 px width. | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:102 | [LOW] F18 – Transport dashboard chart: the ticket-count line uses the revenue axis, so 1 ticket is drawn | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:105 | [LOW] F19 – Monitoring > History / Triggers show raw technical codes in both languages: | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:109 | [LOW] F20 – Security > Import/Export shows internal table names (core_branch, ws_contact) to users. | Regression covered — E2E/SMS behavioral tests |
| Brainstore_E2E_Test_Report_2026-12-01.txt:111 | [LOW] F21 – Parcels status filter chip says "Receipt". Use "Received" to match Saved/Shipped/Delivered. | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:113 | [LOW] F22 – Accounting > New entry: the column header renders "Libelle" (no accent) before the JS loads, | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:116 | [LOW] F23 – HR > Contract types: Renewal shows "None" for CDI/SAISON. "No renewal" or "—" reads better. | Code checked; browser verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:118 | [TO VERIFY] A1 – Payroll journal entry (00003/2026): the employer parts of FNE and Crédit foncier are | Decision — mapping regression covered; accountant confirmation open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:130 | [T1] Transport > Statistique – all 11 reports (Voyages, Billets, Bagages, Colisage, Recettes, | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:141 | [T2] RH > Rapports – all 5 reports (Fiche de présence, Fiche de paie, Fiche des dépenses, | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:152 | [T3] Paie > Salaires > Bulletin (payslip) – mixed in BOTH languages. | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:164 | [T4] Comptabilité > Saisies > Opérations > entry detail – mixed in BOTH languages. | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:174 | [T5] Transport > Trésorerie > Opérations > Nouveau: field "Partner" (FR: "Partenaire"). | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:175 | [T6] RH > Configuration > Grille salariale > Nouveau: field "Sort order" (FR: "Ordre d'affichage"). | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:182 | [E1] Configuration > Settings: half-translated help text | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:184 | [E2] Parcels: success toast "Colis SIEGE00002/26 enregistré · 2.000 XAF". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:186 | [E3] Treasury > Operations: "Une opération validée ne se modifie pas : invalidez-la". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:187 | [E4] Communication > SMS sending: "0 caractère(s) · 1 SMS". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:189 | [E5] Notifications: "Demande d'explication DEM001/26" (title stored in French). | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:192 | [E6] Settings: "Factures, bulletins, reçus, tickets et états imprimés sont édités dans…". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:193 | [E7] Security > Import/Export: "Importer les agences", "Importer les contacts", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:195 | [E8] Security > Modules > Install: "Déposez le paquet du module", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:197 | [E9] Security > Backups > Import: "Importer une sauvegarde", "Déposez une archive .bsk", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:199 | [E10] Monitoring > History: "Échec de connexion · admin", "Validated · 00008/2026 · pièce OD-0005/26". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:200 | [E11] Dashboard: "Disk space 0.1 Mo". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:201 | [E12] ⌘K search: placeholder "Rechercher un écran, un utilisateur, un profil…", header "ÉCRANS" | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:205 | [E13] Dashboard chart: x-axis label "Déc*". Tooltips mix languages: "Jan · gross", "Feb · gross", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:209 | [E14] Payroll > Salaries: "1 avertissement(s) de la dernière simulation", "Voir". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:214 | [E15] Leave form, server validation: "La date de fin précède la date de début". | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:215 | [E16] Payslip: see T3. | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:216 | [E17] Over-translated proper noun: "Caisse Nationale de Prévoyance Sociale" is shown as | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:221 | [E18] Dashboard chart tooltips: "Jan · produits", "Jan · charges", "Mar · produits/charges", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:223 | [E19] Statement / chart of accounts labels half-translated word by word: | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:228 | [E20] Transactions > Import: "Importation des opérations", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:231 | [E21] Entry detail: see T4. | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:234 | [E22] Point of sale: "0 ligne(s)", "Panier vide", "Touchez un article pour l'ajouter.", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:236 | [E23] Settings: hidden labels (aria-label, read by screen readers) still French: "Format Client", | Catalogue/code checked; rendered-page verification open |
| Brainstore_E2E_Test_Report_2026-12-01.txt:240 | [E24] Dashboard revenue chart: month axis "August" among 3-letter months. | Catalogue/code checked; rendered-page verification open |
