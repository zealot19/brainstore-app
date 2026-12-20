"""Reviewed business meanings. Metadata and constraints come from extract.py.

Descriptions explain the current implementation, not legal/accounting policy.
"""
PURPOSES={
'core':{
'BaseModel':'Shared contract for company-owned records: UUID identity, audit stamps, version counter and logical deletion.',
'Company':'A tenant company. It is the root used to separate one company’s records from another’s.',
'CompanySettings':'Company identity, regional/document preferences, session policy and replication settings.',
'CompanySettingsVersion':'A saved snapshot of a company-settings revision, with its author and time.',
'Branch':'A shared company branch/site used to scope users, operations and reports across modules.',
'Currency':'A company currency and its local/display identity; dated exchange rates are kept separately.',
'ExchangeRate':'A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history.',
'NumberSequence':'An instance-local sequence used to allocate human-readable business numbers.',
'Notification':'A notice addressed to one user, with a link to the record or action requiring attention.',
'Attachment':'An uploaded file attached by object type and UUID to a record in any module.',
'Draft':'A user’s unfinished form data for a screen, separate from a saved business record.'},
'iam':{
'SyncStamped':'Shared UUID and timestamps for synchronized permission/catalogue rows without their own company field.',
'ModuleCatalog':'Catalogue of the module codes understood by the application’s access-control system.',
'FunctionCatalog':'A function within a module, used to group screens/actions in permission assignment.',
'PrivilegeCatalog':'One action permission belonging to a function, such as read, create or validate.',
'Profile':'A company role/profile whose module, function and privilege grants are stored in separate membership records.',
'ProfileModule':'A profile’s enabled module membership; enabling a module alone does not grant every action.',
'ProfileFunction':'A profile’s enabled function membership within the module catalogue.',
'ProfilePrivilege':'A profile’s explicit grant of an action permission.',
'User':'An individual application account, with identity, authentication state, branch access and assigned profiles.',
'UserSession':'An instance-local application session used for inactivity locking, session limits and remote closure.',
'PasswordHistory':'A historical password hash used to prevent reuse; it is not a recoverable password.',
'LoginAttempt':'An authentication attempt and outcome, used for security tracing.',
'PasswordResetToken':'A hashed, expiring, single-use token record for account activation or password reset.'},
'plateforme':{
'InstalledModule':'The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.',
'ModuleUpdateJob':'Progress, pre-update backup and outcome of a module package installation/update job.',
'Backup':'An instance-local module backup/archive with integrity, encryption and restoration metadata.',
'MaintenanceRun':'A record of a maintenance operation and the space/items it freed.',
'BackgroundJob':'A durable at-least-once work item with deduplication, retries and a worker lease.',
'PlatformOperatorGrant':'An explicit, instance-local grant of platform-level authority, separate from company profiles.',
'CommercialPackage':'Commercial offer metadata and limits; it is not the signed licence that authorizes module access.',
'InstitutionCommercialProfile':'The commercial offer assigned to a tenant company.'},
'documents':{
'DocumentTemplate':'A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.',
'DocumentTemplateVersion':'An immutable-style historical copy of one template revision’s source and parameters.',
'PrintSettings':'Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.'},
'dataio':{
'ImportRoutine':'A reusable import/export definition: target table, columns, related tables and default values.',
'ImportRoutineField':'One source-column-to-model-field mapping, with its conversion rule.',
'ImportJob':'The uploaded source, preview, validation report, pre-import backup and outcome of an import attempt.',
'ExportJob':'A record of an export request, its filters and row count.'},
'messagerie':{
'MailServer':'Incoming and outgoing mail server settings shared by company mail accounts.',
'MailAccount':'A user/system mailbox connection, with encrypted credentials and synchronization/test state.',
'MailMessage':'A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.',
'MailAttachment':'A file belonging to a cached external email message.',
'InternalMessage':'A message/draft inside the application, distinct from SMTP/IMAP mail.',
'InternalRecipient':'One internal-message recipient’s delivery kind, read state and local deletion state.'},
'audit':{
'AuditTrigger':'A configured rule selecting which module/function actions are traced and how their audit label is rendered.',
'AuditEvent':'An append-only application audit event with actor, object, request and optional diagnostic details.'},
'sync':{
'ChangeLog':'The local append-only change outbox used to replicate registered model row changes between instances.',
'SyncCursor':'An agency node’s watermark for the last master change-log item pulled.',
'Site':'A configured central or agency replication endpoint and its observed health.',
'AgencyPresence':'The master’s last heartbeat from an agency node.',
'OnlineBookingJob':'A master-to-agency job relaying an online booking request; its result is separate from ordinary model replication.',
'SyncBatch':'A summary of one push/pull synchronization run and its operation/error counts.',
'SyncConflict':'A recorded disagreement between local/remote row versions and the resolution taken.'},
'espace':{
'UserPreference':'A named preference value belonging to one user.',
'Task':'A personal dated calendar task or reusable task template, with completion/reminder state.',
'Contact':'A public or private address-book entry owned by a user.'},
'fleet':{
'ScopedFleetModel':'Shared fleet model validation rejecting related records from a different company or logically deleted records.',
'Catalog':'Abstract company fleet catalogue with a code, display label and active flag.',
'VehicleBrand':'A selectable vehicle manufacturer/brand.',
'VehicleCategory':'A selectable business category for classifying vehicles.',
'FuelType':'A selectable vehicle fuel category.',
'TransmissionType':'A selectable gearbox/transmission category.',
'TractionType':'A selectable traction/drivetrain category.',
'VehicleTag':'A colored label used to group/filter vehicles.',
'ParkingLocation':'A parking/storage location, optionally attached to a branch.',
'VehicleModel':'A manufacturer’s model and its default technical characteristics.',
'DocumentType':'A vehicle document category and its predeparture/expiry requirements.',
'InterventionType':'An intervention category with optional distance/time service intervals.',
'CrewType':'A crew category whose driver flag controls driving-licence requirements and legacy role alignment.',
'FleetSettings':'Company-wide vehicle-document expiry warning lead time.',
'Intervention':'A dated vehicle service/contract intervention, its mileage and cost.',
'Partner':'A vehicle owner/operator partner, including the company’s own fleet and revenue-retention settings.',
'Vehicle':'A bus/vehicle used by trips, with ownership, seat map, technical classification, availability and revenue rates.',
'VehicleDocument':'A vehicle’s numbered/dated document, used for expiry alerts and departure readiness.',
'Breakdown':'A vehicle breakdown diagnosis and repair/availability status.',
'CrewMember':'An operational crew member assigned to planned/actual trips; it is not the HR employee/contract record.'},
'TRANSPORT_PLACEHOLDER':{},
'transport':{
'Settings':'Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.',
'Station':'A departure/arrival/intermediate station, optionally associated with a company branch.',
'SeatMap':'A reusable physical seating-grid definition with a computed usable-seat count.',
'FareClass':'A transport fare/service category used to match schedules, trips and fares.',
'ParcelNature':'A content/nature classification for freight.',
'ParcelType':'A parcel/baggage category with size limits, price bounds and usage restrictions.',
'OperationType':'A classified treasury expense/receipt type with default amount and ledger-account mapping.',
'Route':'An origin/destination route with distance and an ordered intermediate-stop list.',
'RouteStop':'One station’s position in a route’s intermediate-stop sequence.',
'Fare':'A dated, currency-specific price for a route/station pair, fare class and one-way/return journey.',
'DatedRule':'Abstract validity-date fields reused by dated transport rules.',
'TimeBand':'A named departure-time interval used to classify planning slots and trips.',
'VoyageType':'A named trip/service type and its default-selection flag.',
'LoyaltyRule':'A dated points-earning/redemption rule selected by priority and effective date.'},
'trips':{
'RuleCriteria':'Abstract optional match criteria shared by commission and road-fee rules; blank criteria mean unrestricted matching.',
'CommissionRule':'A percentage commission rule selected for a matching trip/route/vehicle context.',
'RoadFeeRule':'A road-fee rule for a matching trip, with its operation type and amount.',
'ScheduleSlot':'A recurring, dated weekday/time plan from which individual trips can be generated.',
'Trip':'An actual planned/departed/arrived journey with frozen seating, crew, sales controls and execution timestamps.',
'PredepartureCheck':'The recorded departure checklist, blocking/warning results and any authorized override.',
'TripEvent':'A chronological operational event for a trip, with actor and optional structured details.'},
'ticketing':{
'Customer':'A transport loyalty customer, with identity/contact details and accumulated points.',
'LoyaltyMove':'A signed points adjustment with its reason and optional originating ticket.',
'Ticket':'A passenger journey entitlement/reservation, assigned seat, sale-price snapshot and payment/cancellation state.',
'SeatHold':'A short-lived seat lock while a clerk completes a sale; it is not a paid ticket.'},
'courier':{
'Baggage':'Baggage accompanying a trip/passenger, its collected price and withdrawal evidence.',
'Parcel':'A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.',
'ParcelEvent':'A chronological freight tracking event for a parcel.',
'ParcelHandover':'One actual handover of some/all received pieces, including recipient identity and home-delivery fee.'},
'treasury':{
'Treasury':'The shared cash, bank or Mobile Money account used by transport, payroll and commerce.',
'CashSession':'A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.',
'ExplanationRequest':'A formal request to explain a cash discrepancy, with due time and response state.',
'Operation':'The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.',
'Payment':'A transport collection-register row allocated to its ticket/baggage/parcel, cashier session and tender.',
'TreasurySettings':'A branch’s shift length and whether partial parcel withdrawals are allowed.',
'Denomination':'A monetary bill/coin denomination used for cash counting.',
'ValueType':'A named non-cash/other-value category offered during counting.',
'PaymentMethod':'An enabled transport tender/mode and whether it requires an actual payment.',
'RefundPolicy':'A baggage/parcel refund rule defining percentage/fixed deduction according to its category.'},
'hr':{
'PayTarget':'Abstract payout method and bank/cash account selection reused by HR contracts, beneficiaries and loans.',
'HrSettings':'Company HR/payroll calculation policy, numbering, CNPS metadata, overtime/leave rules and approval segregation.',
'HrSettingsVersion':'A saved version of HR settings used to trace configuration changes.',
'Department':'A company department/service and its optional parent in the organization tree.',
'SalaryCategory':'A pay-grid category and its approved minimum salary.',
'WorkSchedule':'A weekly work-hour pattern, including daily time slots and night-work classification.',
'Position':'A job position with organizational, schedule and salary-category defaults.',
'Grade':'A personnel grade/rank and its display/report order.',
'Partner':'An HR organization receiving deductions (tax/social/mutual) or supplying external staff.',
'ContractType':'A contract category with duration, renewal and maximum-term limits.',
'ExpenseType':'An HR payment category and its accounting mapping.',
'Scale':'A calculation scale containing ordered threshold/rate/index brackets.',
'Rule':'A versioned restricted-language payroll calculation formula and its parameters.',
'RuleVersion':'A historical formula revision preserved for calculation traceability.',
'Allowance':'An earning/benefit item with attribution, proration/tax and ledger-mapping rules.',
'SalaryBase':'A named, optionally capped sum of selected earnings used as a deduction/calculation base.',
'Deduction':'An employee withholding and/or employer contribution, calculated from a base, dependent item, scale or formula.',
'LeavePermission':'A type of absence permission and its paid/leave-deduction defaults.',
'Holiday':'A non-working date range excluded by relevant HR calendar calculations.',
'Person':'The employee’s personal and administrative dossier, separate from employment contracts and login accounts.',
'PersonExperience':'One past-employment entry in an employee dossier.',
'PersonEducation':'One education/diploma entry in an employee dossier.',
'PersonChild':'One child/dependent record used in family and payroll context.',
'PersonDocument':'A file stored in an employee dossier, with category and expiry evidence.',
'Contract':'An employee’s dated employment contract, organizational assignment, compensation and payment destination.',
'ContractAllowance':'A permanent earning amount attached to a contract.',
'ExternalStaff':'A non-employee/external worker’s assignment, supplying organization and payment terms.',
'Internship':'An intern’s placement, tutor, dates and compensation/payment terms.',
'PayPeriodField':'Abstract YYYY-MM selection for an HR event paid through a particular payroll month.',
'LeaveRequest':'A requested/approved employee leave period and any associated allowance payout details.',
'Absence':'An employee absence and its justification, pay and leave-balance treatment.',
'Suspension':'A disciplinary/unpaid suspension with dates/duration and target payroll month.',
'CareerMove':'A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.',
'Transfer':'A dated branch/department reassignment with application state and previous assignment snapshot.',
'Mission':'A business trip/mission, destination and expense allowance/payment treatment.',
'Training':'An employee training event, organizer, fees, certificate and attendance/completion state.'},
'payroll':{
'PayItemAssignment':'A manual earning assigned permanently or for a selected month to one contract.',
'Loan':'An employee loan/advance/gift and its repayment terms, disbursement and recovered balance.',
'LoanInstallment':'One scheduled payroll recovery of a loan and the payslip that retained it.',
'PayPeriod':'A company payroll month and its open/closed lifecycle.',
'PayRun':'One payroll simulation run, including filters, frozen settings/configuration and warnings/errors.',
'Payslip':'One contract’s monthly payroll result and grouping snapshot, with separate approval and settlement states.',
'PayslipLine':'An earning, deduction or employer-charge line preserving its source and rule revision.',
'Payment':'An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.',
'DipeDeclaration':'A stored monthly declaration-file result, generation inputs and totals; storage does not prove external filing.'},
'accounting':{
'AccountingSettings':'Company accounting year, journals, numbering and posting/validation policy.',
'AccountingSettingsVersion':'A historical saved accounting-settings snapshot.',
'FiscalYear':'An accounting exercise with dates, open/closed state and stored closing result/snapshot.',
'Account':'A general-ledger account in the number-prefix hierarchy, with opening balance and posting eligibility.',
'Journal':'An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers.',
'JournalSequence':'The last validated voucher number for one journal/year, separate from entry identity.',
'EntryTemplate':'A reusable accounting-entry scheme, its editable/controlled behavior and required evidence.',
'EntryTemplateLine':'One expected debit/credit/balancing flow in an entry template, with allowed account prefixes.',
'ImportBatch':'A batch built from a producer module and date range, with duplicate fingerprint and validation report.',
'Entry':'A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.',
'EntryLine':'One debit or credit posting to a ledger account inside an entry.',
'ImportSource':'A producer-source-code-to-ledger-account mapping used when importing other modules.'},
'business':{
'BizSettings':'Company commercial tax, credit, stock, default-payment and archiving policy.',
'BizSettingsVersion':'A historical saved commercial-settings snapshot.',
'Numbering':'A per-document-object manual/automatic/semi-automatic numbering format.',
'SalesRep':'A sales representative, optionally linked to an application account.',
'Partner':'A commerce customer or supplier with credit, tax, payment, bank and delivery terms.',
'Family':'An article/packaging catalogue family.',
'Unit':'A named stock/sales unit of measure.',
'Promotion':'A dated discount/promotion rule assigned to articles/lines.',
'Article':'A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.',
'PriceRange':'One quantity bracket offering a discount or fixed sales price for an article.',
'Packaging':'A stocked/depositable packaging reference distinct from the goods it accompanies.',
'Warehouse':'A stock location attached to a branch with keeper and manager access.',
'StockLot':'The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.',
'StockMove':'An append-only stock movement with before/after quantities, costing and reversal lineage.',
'StockCount':'A physical count snapshot used to reconcile theoretical and counted stock.',
'Transformation':'A stock conversion consuming one article quantity and producing another.',
'Document':'A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.',
'DocumentLine':'An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking.',
'ContractEvent':'A dated lifecycle event (for example suspension/restart/termination) for a recurring commercial contract.',
'Settlement':'A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.',
'Allocation':'The part of one settlement applied to one commercial document.',
'OperationNature':'A category/account/default for commercial miscellaneous operations.',
'Operation':'A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.',
'CashCount':'A recorded denomination count, expected balance and discrepancy for a treasury account.',
'PosSession':'A point-of-sale cash-desk day/shift and its sales/cash/credit totals.',
'BankStatement':'Imported bank evidence for reconciliation; importing does not itself create financial movements.',
'BankStatementLine':'One signed statement amount optionally matched to an existing treasury operation or collection.'},
'sms':{
'SmsAccount':'The company SMS gateway configuration, encrypted API credential and application credit balance.',
'SmsTopup':'An auditable application SMS-credit top-up with before/after balance and payment reference.',
'SmsTemplate':'A reusable SMS body, optionally selected for an automatic business event.',
'SmsList':'A dynamic or manually entered recipient list and its population filters.',
'SmsCampaign':'A grouped SMS send operation and its aggregate recipient/segment outcomes.',
'SmsMessage':'One recipient’s SMS payload, queue/provider outcome and originating business reference.'},
'auth':{
'Group':'Django’s framework permission group; application company profiles are separate iam.Profile records.',
'Permission':'Django’s framework model permission identified by content type and codename.'},
'contenttypes':{'ContentType':'Django’s registry identifying a model by application label and model name.'},
'sessions':{'Session':'Django’s signed/encoded server-side session data and expiry; application session tracking is in iam.UserSession.'},
}
PURPOSES.pop('TRANSPORT_PLACEHOLDER')

COMMON={
'id':'The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code.',
'company':'The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company.',
'created_at':'When this record was created. Used to order events and trace when work entered the system.',
'created_by':'The user recorded as the creator. BaseModel fills it from the current request context when available.',
'updated_at':'The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling.',
'updated_by':'The most recently recorded modifying user; BaseModel takes it from the current request context when available.',
'version':'The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock.',
'is_deleted':'Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row.',
'deleted_at':'When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data.',
'code':'A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.',
'name':'The human-readable name used to identify the record in lists and selections.',
'label':'The display wording describing this record or transaction; it is separate from its technical identifier.',
'description':'Additional descriptive information explaining the record beyond its short name or code.',
'comments':'Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields.',
'comment':'A free-text explanation accompanying this operation or configuration.',
'note':'A short contextual note recorded with this event or action.',
'notes':'Supplementary descriptive notes for this reference record.',
'observation':'A free-text operational observation preserved with the transaction.',
'number':'The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key.',
'ref':'The catalogue/business reference used to identify this item in transactions.',
'reference':'The source voucher, receipt or external reference used to reconcile this record with supporting evidence.',
'active':'Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off.',
'is_active':'Whether this account/reference is enabled. Disabling it is different from deleting historical records.',
'is_system':'Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration.',
'status':'The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.',
'kind':'The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.',
'group':'A grouping/classification key used to organize this record or its processing category.',
'role':'The business role/classification of this record, distinct from an application permission grant unless the model is an access-control model.',
'position':'The sequence/order of this child row within its parent, not an employee job position when stored as a number.',
'sort_order':'The order in which this reference or calculation line is presented/processed relative to its peers.',
'display_order':'The order used to present this reference in selection lists.',
'phone':'A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients.',
'email':'A contact email address. Storing it does not prove mail has been sent or delivered.',
'address':'The recorded postal/street address used for contact, documents or operational location.',
'city':'The city associated with this company/person/site; it supplies location and printed address information.',
'country_code':'A stored country code used to classify the address/jurisdiction in the configured choice list.',
'po_box':'Postal box/address details used in correspondence and printed documents.',
'first_name':'The person’s given name used in identity displays and searches.',
'last_name':'The person’s family name used in identity displays and searches.',
'full_name':'The complete display name for this person/dependent.',
'display_name':'The display identity used where a full personal dossier is not required.',
'birth_date':'The person’s date of birth used for identity and age-related context.',
'birth_place':'The recorded place of birth used in identity details.',
'sex':'The stored sex category used in the personal dossier and applicable reports/calculation context.',
'bank_account':'The bank account reference supplied for payment instructions; this text is not a link to the shared treasury ledger.',
'bank_name':'The name of the beneficiary’s banking institution used in payment details.',
'niu':'The taxpayer identifier included in the organization’s tax/contact/document details; model validation and administrative verification are separate.',
'rccm':'The commercial-register identifier recorded for company/partner documents.',
'tax_id':'The partner’s taxpayer identity printed or referenced in business records.',
'trade_register':'The partner’s commercial registration identifier.',
'currency':'The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history.',
'currency_code':'The currency code used to present the commercial offer’s prices.',
'start_date':'The beginning date of this record’s effective/event interval. Related end-date and business-state checks determine when it applies.',
'end_date':'The ending date of this record’s effective/event interval. Blank/null has the meaning defined by the owning workflow, rather than automatically meaning today.',
'date':'The business/accounting date assigned to this operation; it can differ from the technical creation timestamp.',
'at':'When this event, action or snapshot was recorded.',
'valid_from':'The beginning of the period in which this rate/rule/plan can be selected.',
'valid_to':'The last date of applicability for this rate/rule/plan; nullable values permit an open-ended configuration where the selector supports it.',
'year':'The reference year used to select/group this exercise, period, numbering sequence or qualification.',
'month':'The numeric calendar month used with the year to identify a payroll period.',
'period':'The payroll or billing period key associated with this record. For payroll it is a YYYY-MM string; model-specific overrides explain other period selectors.',
'pay_period':'The YYYY-MM payroll month to which this HR event’s salary-paid effect is assigned.',
'amount':'The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone.',
'price':'The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee.',
'default_amount':'The amount proposed when this operation/template is used; an approved transaction can require a different actual amount.',
'rate':'The percentage or conversion factor used by this rule; the specific calculation is described by the owning model.',
'vat_rate':'The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate.',
'gl_account':'A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account.',
'account_code':'The general-ledger account number/prefix for this partner/category in accounting imports; it is stored as text rather than an Account foreign key.',
'account_stock':'The ledger account mapping used for this catalogue item’s stock value in accounting integration.',
'account_variation':'The ledger account mapping used for this article’s inventory-value change/stock movement counterpart.',
'account_sale':'The ledger account mapping used for revenue from this article during sales imports.',
'account_purchase':'The ledger account mapping used for purchases/expenses for this article.',
'gl_third':'The third-party/payable ledger mapping used when exporting/importing this payroll item.',
'gl_charge1':'The first expense-side ledger mapping available to payroll accounting integration.',
'gl_charge2':'The second expense-side ledger mapping available to payroll accounting integration.',
'payment_mode':'The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money.',
'pay_mode':'The payout method used for this HR record, such as cash, transfer, cheque or inclusion in salary.',
'payment_days':'The agreed payment delay used to derive commercial due dates.',
'due_date':'The date by which this payable/task/cheque is due; the workflow uses it for ordering, aging or collection.',
'due_time':'The planned local time of the calendar task, separate from its due date.',
'due_hours':'The permitted response delay in hours for a cash-explanation request.',
'reason':'The recorded business reason for this decision, movement or adjustment.',
'cancel_reason':'The explanation retained when this commercial record is cancelled.',
'cancellation_reason':'The explanation retained when this journey/ticket is cancelled.',
'invalidate_reason':'The explanation required when undoing validation of this commercial operation.',
'invalidation_reason':'The explanation retained when a treasury movement is invalidated/reversed.',
'error':'The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result.',
'last_error':'The most recently recorded service/connection/worker error.',
'finished_at':'When the processing attempt finished, whether successfully or unsuccessfully as indicated by status.',
'started_at':'When this processing run or operational journey actually began.',
'closed_at':'When this period/session was closed by its workflow.',
'closed_by':'The user recorded as closing this period/session.',
'validated_at':'When this record was approved/validated by its business workflow.',
'validated_by':'The user recorded as approving/validating the transaction.',
'file_name':'The original/display filename retained for identification and download.',
'size':'The declared/stored file size in bytes, except when a numbering configuration explicitly uses this name for digit width.',
'mime':'The stored media/MIME type used to identify and serve the attached file.',
'file':'The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend.',
'expires_at':'The expiration timestamp after which this temporary token, hold, booking job or entitlement must no longer be treated as current.',
'expires_on':'The last valid date of this document or licence, used for expiry checks and alerts.',
'issued_on':'The issue date on a vehicle identity/compliance document.',
'uploaded_by':'The user recorded as supplying this uploaded document.',
'uploaded_at':'When this document upload was recorded.',
'paid_amount':'The amount already settled against this entitlement/document. The unpaid balance is derived from its total and applicable settlement rules.',
'locked':'Whether normal editing of this commercial document is locked by the workflow.',
'archived':'Whether this commercial document has been moved out of the normal active-document view.',
'opening_balance':'The initial balance used before subsequent recorded movements. Do not enter the same opening value again as a duplicate movement.',
'min_balance':'The account’s configured minimum balance used by treasury validation.',
'allow_negative_balance':'Whether this treasury account permits validated operations that would leave its balance below zero, subject to service checks.',
'keeper':'The warehouse keeper’s descriptive identity, separate from the manager-user permission list.',
'quantity':'The number of units/SMS/pieces recorded by this operation; the owning model defines the unit.',
'weight_kg':'The mass normalized to kilograms for limits/pricing, distinct from any originally entered unit.',
'volume_m3':'The recorded volume in cubic metres used for category limits and freight/baggage handling.',
'count':'The total number of pieces in the baggage/parcel registration.',
'declared_value':'The sender/owner’s declared value of the goods, used in configured pricing and evidence.',
'unit_price':'The agreed price for one unit on this transaction line/movement.',
'unit_cost':'The cost assigned to one stock unit for valuation and margin calculations.',
'qty':'The quantity of article/packaging units carried by this document or stock movement.',
'interest_pct':'The percentage added to loan principal when deriving the total repayable amount.',
'monthly_hours':'The monthly hours basis used with the selected salary frequency to compute hourly/daily equivalents.',
'base_salary':'The contractual base remuneration for the selected pay frequency, subject to salary-grid and payroll rules.',
'seniority_years':'The employment seniority used/snapshotted during payroll calculation.',
'tasks':'The work/responsibilities expected for this job or external assignment.',
'matricule':'The personnel identifier used in HR records and employee-account matching; it differs from the login username.',
'personal_email':'A private contact email, separate from the work address used for account matching.',
'work_email':'The professional email used for workplace contact and, in relevant account/dossier workflows, employee matching.',
'personal_phone':'A private contact telephone number.',
'work_phone':'A workplace telephone number used for professional contact.',
'phone1':'The primary HR contact telephone number.',
'phone2':'An additional HR contact telephone number.',
'bank_code':'The bank component of the bank-account identifier.',
'agency_code':'The banking-branch component of the bank-account identifier; it is not the ERP branch foreign key.',
'account_number':'The account-number component of the bank-account identifier.',
'rib_key':'The check-key component of the bank-account identifier.',
'rib':'The complete supplied bank-account identity used in payment details.',
'swift':'The bank’s SWIFT/BIC identifier for payment instructions.',
'iban':'The supplied international bank-account identifier.',
'weight':'The originally entered shipment weight before normalization to kilograms.',
'weight_unit':'The unit in which shipment weight was entered; the service converts it to weight_kg.',
'latitude':'The station’s north/south coordinate used to locate it geographically.',
'longitude':'The station’s east/west coordinate used to locate it geographically.',
'distance_km':'The route length in kilometres, including its use in long-distance freight pricing.',
'email_signature':'The user’s stored signature appended by relevant mail composition flows.',
'language':'The user’s interface language preference; it is separate from company printed-document language.',
'avatar':'The user’s stored profile image.',
'out_of_service_reason':'The recorded reason a vehicle is unavailable for operational use.',
'licence_number':'The crew member’s driving-licence identity, required for driver categories.',
'symbol':'A compact display symbol for a currency/article, separate from its stable code/reference.',
'color':'A display/vehicle color description; it does not define a business status.',
'brand':'The manufacturer identity or linked brand catalogue, according to the field’s relationship type.',
'plate':'The vehicle’s registration plate used in operational lookup and trip documents.',
'vin':'The vehicle identification/chassis number.',
'manufacture_year':'The vehicle’s year of manufacture.',
'registration_date':'The date the vehicle was registered.',
'odometer_km':'The recorded vehicle mileage in kilometres, used for service/history context.',
'payload_kg':'The rated load capacity in kilograms.',
'doors':'The number of vehicle doors.',
'horsepower':'The vehicle’s rated power in horsepower.',
'location':'The physical location identifier within a warehouse/parking context.',
'shelf_life_months':'The storage-life duration in months used when expiry tracking is enabled.',
'alert_qty':'The stock quantity threshold used to flag low stock.',
'period_count':'The number of period units making up a recurring billing interval.',
'prorata':'Whether this earning/subscription is adjusted proportionally for the relevant part-period, as implemented by its calculation workflow.',
'websiTE':'',
}
COMMON.pop('websiTE')

# Exact model.field explanations override shared terms whose meaning changes by context.
OVERRIDES={}


def define(model, values):
    for name,description in values.items():OVERRIDES[model+'.'+name]=description

def entries(text):
    """Readable one-line field descriptions; fail on accidental duplicates."""
    for line in text.strip().splitlines():
        if not line.strip():continue
        name,description=line.split(' | ',1)
        if name in COMMON:raise ValueError('Duplicate shared role '+name)
        COMMON[name]=description

entries('''
account_type | Classifies a bank account as current or savings for commercial account details.
analytic_code | A branch’s analytic/reporting code shared with accounting context; it is not the branch UUID.
answer | The cashier/addressee’s response to an explanation request, retained with its response state.
answered_on | When an explanation response was submitted.
app_label | Django application identifier used with the model name to locate a framework content type.
body | The stored message/notice content delivered or displayed by the owning communication workflow.
birth_country | The country recorded in the employee’s birth identity.
bank_domiciliation | The bank/domiciliation details for the HR organization receiving payments.
certificate | The qualification/certificate evidence recorded after training.
children_count | The employee’s declared number of children used in payroll family context; detailed child records are stored separately.
cnps_centre | The social-security registration office recorded in the employee dossier.
cnps_no | The employee’s social-security registration number.
cnps_registered_on | The employee’s social-security registration date.
cnps_number | The company social-security identity shown in administrative/document details.
codename | Django permission’s machine-readable action code within its content type.
company_name | The employer/organization name stored on an address-book contact.
completed_on | When a vehicle intervention was completed; blank means no completion date has been recorded.
country_of_origin | The country associated with the vehicle manufacturer/brand.
current_version | The currently active saved revision of this formula/template; its historical revisions are separate rows.
date_format | The company’s preferred date presentation pattern, not the database date-storage format.
date_from | The beginning date used to select recipients for a dynamic SMS list.
date_to | The ending date used to select recipients for a dynamic SMS list.
delivery_address | The delivery-address snapshot/default used for commercial documents.
delivery_days | The partner’s expected delivery delay in days.
delivery_mode | The selected delivery arrangement used on commercial documents or proposed from partner defaults.
delivery_name | The delivery recipient/contact name used on commercial documents.
delivery_phone | The delivery contact’s telephone number.
deposit_date | The date this stock lot entered storage; it supports lot history and expiry calculations.
deposit_days | The agreed duration for returnable/deposit packaging in a commercial document.
deposit_price | The deposit amount charged for one unit of returnable packaging.
detail | The longer transaction narrative accompanying its short accounting/treasury label.
diagnosed_on | The date a vehicle breakdown was diagnosed.
dimensions | The catalogue item’s descriptive dimensions used in identification and logistics.
diploma | The diploma/qualification recorded for education or an internship.
disciplinary_max_days | The configured maximum duration of disciplinary suspension in days.
document_warning_days | The lead time in days for flagging vehicle documents nearing expiration.
done_at | When a personal task was marked complete; reopening changes the completion state through its service.
driving_licence_expires_on | The expiry date of the employee’s driving licence, used for dossier/compliance alerts.
driving_licence_no | The employee dossier’s driving-licence number; operational crew licence identity is stored separately.
emergency_contact | The contact information to use in an employee emergency.
employer | The previous employer named in a personnel experience entry.
employer_cnps_centre | The employer’s social-security registration office used in payroll/declaration metadata.
employer_cnps_date | The employer’s social-security registration date.
employer_cnps_no | The employer’s social-security registration number used in declaration inputs.
end_month | The YYYY-MM end of a previous employment experience; it differs from the dossier’s current contract dates.
end_reason | The reason the tracked application session ended, such as logout, timeout or administrative closure.
end_time | The ending local time of a named transport time band.
ended_at | When the tracked application session was ended.
endpoint | The SMS HTTP gateway URL to which the sender submits message requests.
effective_date | The date from which a promotion/reclassification is intended to affect the employment contract.
expiry_date | The stock lot’s expiry date used to identify expired/perishable inventory.
external_number | The number supplied by the customer/supplier on the external document, distinct from the ERP’s internal document number.
father_name | The employee’s father’s name retained in the personal dossier.
fax | The company fax contact included in administrative identity details.
fees | The cost/allowance amount recorded for a mission or training, with payment handled separately by the appropriate workflow.
fiscal_horsepower | The vehicle’s administrative/tax horsepower classification, separate from engine power.
fixed_on | The date a vehicle breakdown was recorded as repaired.
footer_text | Company wording inserted into supported document footers.
front_note | The configurable note printed on the front of a passenger ticket.
fuel | The vehicle’s legacy free-text fuel description; the fuel_type relationship provides the structured catalogue alternative.
generated_at | When the declaration output was generated and stored.
gift_label | The description of the loyalty reward offered when points are redeemed.
has_attachments | Cached indication that an external email contains attachments; attachment rows/files are stored separately.
hired_on | The employee’s original hiring date used in seniority/employment context; it may precede the current contract start.
home_address | The home-delivery address recorded for this particular handover.
home_delivery_address | The parcel’s scheduled home-delivery address.
home_delivery_fee | The parcel-level accumulated/recorded home-delivery fee, distinct from the original freight price.
home_fee | The home-delivery fee associated with this specific handover, separate from freight charges.
id_card_expires_on | The employee national identity card’s expiration date.
id_card_issued_at | The issuing location/authority recorded for the employee identity card.
id_card_issued_on | The employee national identity card’s issue date.
id_card_no | The employee’s national identity-card number.
id_number | The identity-document number recorded for the person participating in this sale, crew record or handover.
id_type | The classification of the passenger/customer’s identity document, such as national ID or passport.
installed_at | When the module was first installed for the company.
internship_max_months | The configured maximum internship duration in months.
interval_days | The elapsed-day interval configured for this intervention/service type.
interval_km | The mileage interval configured for this intervention/service type.
invalidated_at | When validation of the treasury operation was undone.
is_default | Whether this reference is proposed as the default choice in its applicable selection flow.
is_dependent | Whether this child is considered a dependent in the employee family context.
is_draft | Whether the internal message is still a draft rather than a sent message.
is_driver | Marks a crew type as a driver type; model validation requires licences and saving aligns members’ legacy roles.
is_ignored | Whether this source column is intentionally skipped by an import mapping.
is_late | Records the ticket’s late-passenger handling flag without changing the journey’s own lifecycle state.
is_leaf | Whether this ledger account has no child account and is a final posting account under the configured posting policy.
is_legal | Marks the non-working date interval’s configured legal/public-holiday category; it does not certify statutory correctness.
is_local | Marks the company’s local currency; its effective rate is one rather than a fetched exchange-rate row.
is_main | Marks a treasury account as the principal account for its relevant selection context.
is_own_fleet | Identifies the fleet partner representing the company’s own vehicles rather than an external owner.
is_permanent | Whether the earning item is eligible for permanent/recurring attribution.
is_read | Identifies the privilege representing view/read access, used when assembling access grants.
is_retired | Records the contract holder’s retired-worker classification for applicable payroll rules.
is_return_leg | Identifies the ticket as the return segment of an outward/return pair.
is_superuser | The account’s application-wide superuser flag. Platform-operator authority is still a separate explicit instance-local grant.
is_template | Marks a personal task as a reusable template rather than a scheduled calendar occurrence.
is_variable | Whether the earning item is eligible for monthly variable attribution.
job_title | The person/contact’s descriptive job title; it does not grant application permissions.
justified | Whether the employee absence has an accepted justification, separately from paid/unpaid treatment.
last_gift_on | The date of the customer’s most recently recorded loyalty reward redemption.
last_latency_ms | The last observed round-trip latency to a replication site in milliseconds.
last_login | Django’s authentication last-login timestamp; the app also maintains its own login-tracking fields.
last_login_at | The application’s recorded latest successful login timestamp.
last_number | The last voucher number allocated by this journal/year sequence.
last_run_at | When the import/export routine last ran according to its management workflow.
last_seen | The latest agency heartbeat timestamp recorded by the central instance.
last_seen_at | The tracked session’s last observed activity, used for locking/expiry decisions.
last_sync_at | When the mailbox/site last recorded successful synchronization; model context identifies which synchronization service.
last_test_at | When the mail connection was last tested.
last_uid | The latest remote mailbox UID cursor recorded for incremental message synchronization.
legal_form | The company’s registered legal form stored for administrative and printed identity.
legal_name | The company’s registered/full legal name used in official document headings.
link | The application URL opened when the user follows a notification.
local_currency_code | The configured company-local currency code, used as the base for dated exchange-rate conversions.
lock_reason | The recorded explanation for the account’s locked state.
locked_at | When the tracked application session was locked pending password re-entry.
logo | The stored image used for company/user-facing document identity; the file contents live in storage rather than in this database column.
login | The mailbox login identity supplied to the configured mail server; it may differ from the email address.
lost_count | The number of parcel pieces reported lost rather than received/handed over.
main_table | The import/export routine’s target table identifier; deployment and allow-list checks decide whether it may actually be written.
manufacturer | The product/packaging manufacturer’s descriptive name.
marital_status | The employee’s recorded civil/marital status used in the dossier and payroll context.
max_attempts | The maximum processing-attempt count allowed before a background job is left failed.
max_concurrent_sessions | The company policy limiting simultaneously active application sessions per user.
max_credit | The configured credit bound used by the owning record’s business rules.
max_failed_logins | The company policy threshold for failed authentication attempts before the account is locked.
max_pending_explanations | The maximum unresolved cash-explanation requests tolerated by configured cashier controls.
max_price | The configured upper price bound for this article or parcel/baggage category.
max_qty | The upper quantity boundary of an article price bracket; nullable values permit an open-ended range.
max_total_months | The maximum combined duration of a contract and its renewals under the configured contract type.
max_users | The commercial offer’s advertised user limit; signed module licence limits remain a separate authority.
max_agencies | The commercial offer’s advertised branch limit; signed module licence limits remain separate.
max_volume_m3 | The parcel/baggage category’s maximum permitted volume in cubic metres.
max_weight_kg | The parcel/baggage category’s maximum permitted weight in kilograms.
merchant_number | The treasury/mobile-payment merchant identity used in collection details.
message_id | The external email Message-ID header, used for message identification separately from the mailbox UID.
message_template | The audit-trigger wording template used to build a trace label from available action values.
min_points | The minimum loyalty-point balance required to include customers in this SMS list.
min_price | The lower permitted selling-price bound for the article or parcel/baggage category.
min_qty | The inclusive lower quantity boundary of an article price bracket.
mother_name | The employee’s mother’s name retained in the personal dossier.
must_change_password | Requires the user to replace the password through the account-change flow before continuing normal work.
next_attempt_at | The earliest time the worker should retry the queued background job.
next_value | The next numeric value to allocate from this business-number sequence.
night_range | The configured night-time interval, written as HHhMM-HHhMM, used by relevant HR/overtime logic.
night_work | Whether the work schedule is categorized as involving night work.
opened_at | When the cash shift/account session was opened.
opening_float | The cash float recorded at the start of the transport cashier session.
ops_count | The number of operations considered in this synchronization batch.
ops_ok | The number of synchronization operations recorded as successful in this batch.
ops_error | The number of synchronization operations recorded as failed in this batch.
origin | The source classification of the backup or stock movement; exact codes below identify which workflow created it.
origin_node | The synchronization-node identifier that originally produced this row change.
owner_name | The baggage owner’s name recorded on the registration/label.
package_name | The module-update package filename/reference used by this update job.
packaging_mode | The commercial document’s packaging arrangement, such as sale/deposit treatment where supported.
passport_expires_on | The employee passport’s expiration date.
passport_no | The employee passport number.
password_changed_at | When the account password was last replaced, used by password-age policy.
password_expiry_days | The company policy defining maximum password age in days.
password_min_length | The company’s minimum password-length policy; it is enforced through authentication/account forms and services.
payment_date | The business date of the HR disbursement order.
payment_ref | The cashless/external payment reference recorded on the ticket for reconciliation.
penalty_amount | The cancellation amount withheld from a passenger-ticket refund.
period_end | The final date of the subscription period represented by this generated commercial invoice.
period_start | The first date of the subscription period represented by this generated commercial invoice.
period_from | The beginning of the producer-date interval included in an accounting import batch.
period_to | The end of the producer-date interval included in an accounting import batch.
period_unit | The unit used to interpret/prorate an earning amount in payroll configuration.
person_type | Whether the commercial partner is a natural person or legal organization.
place | The mission/training destination or location.
planned_amount | The amount scheduled to be recovered by this loan installment.
postal_code | The company’s postal/ZIP code stored with its address.
prefix | The text prepended to numbers allocated by the sequence.
preferred_module | The user’s preferred landing module code; it does not independently grant module access.
price_editable | Whether an authorized clerk can edit the parcel/baggage category’s proposed price in its entry flow.
price_monthly | The commercial package’s displayed monthly subscription price, in currency_code.
price_yearly | The commercial package’s displayed yearly subscription price, in currency_code.
progress | The module-update job’s recorded percentage completion for display.
purchase_price | The article’s reference purchase/unit-cost price used as a proposed input in commercial transactions.
purchase_value | The vehicle’s recorded acquisition value.
qualification | The external worker’s descriptive qualification.
queued_at | When the SMS was placed in the application send queue.
rate_employee | The employee-side percentage used when the deduction is percentage-based.
rate_employer | The employer-side percentage used when the contribution is percentage-based.
rate_label | The human-readable rate text frozen on a payslip line; it is presentation, not executable formula code.
read_at | When the notification/internal-recipient entry was marked read.
receipt_required | Whether this transport operation type requires supporting receipt evidence in its workflow.
received_at | When the parcel reception was recorded at destination.
received_count | The number of parcel pieces recorded as received and therefore eligible for subsequent handover.
recipient_id_number | The identity-document number recorded for the parcel recipient.
recipient_name | The parcel/handover recipient’s name preserved for release evidence.
recipient_phone | The destination recipient’s telephone number used for contact/notifications.
recurring | Whether this article/service can participate in recurring subscription billing.
refunded_amount | The cumulative amount recorded as refunded on the passenger ticket.
registered | Whether the commercial partner is configured as registered for the applicable withholding/prepayment treatment.
reject_reason | The explanation retained when an employee leave request is rejected.
reminder_sent_at | When a calendar-task reminder was last recorded as sent, used to avoid repeating the same reminder.
remit_date | The date a cheque was remitted for collection; it is distinct from invoice due date and actual cash settlement.
remote_version | The conflicting row version received from another synchronization node.
renewal_count | The number of renewals already applied to this employment contract.
renewals | The configured maximum renewal count for this contract type.
reopen_count | How often the transport cash session has been reopened; retained for control and traceability.
repaid_amount | The loan amount recovered by recorded payroll repayments, excluding the separate initial advance/already-repaid amount.
replacement_ref | The replacement/substitute reference shown for an article.
requested_on | The business date on which the cash explanation was requested.
requires_expiration | Whether vehicle documents of this type must have an expiry date.
requires_payment | Whether the configured transport tender requires an actual payment rather than a free entitlement.
reservations_allowed | The maximum number of unpaid reservations permitted on the actual trip, according to its sales controls.
residual_value | The vehicle’s recorded residual value, distinct from acquisition/catalogue value.
resolution | The recorded decision applied to a synchronization conflict.
restored_at | When this backup archive was last used for a recorded restoration.
retained_amount | The amount actually withheld for this loan installment, which may differ from its planned amount.
retirement_age | The configured age threshold used by retirement-related HR alerts/context; it is a business setting, not a certification of law.
rows_error | The number of source rows rejected by import validation/processing.
rows_ok | The number of source rows accepted/processed successfully in the import result.
rows_total | The total source-row count considered in the import job.
rule_version | The formula revision recorded on a payslip line so historical calculations can be traced to their rule version.
sale_price | The article’s proposed unit selling price before applicable quantity prices/promotions/document adjustments.
sales_count | The number of sales summarized for this point-of-sale session.
sales_total | The total value of sales summarized for this point-of-sale session.
scheduled_end | The expected end timestamp of a planned transport cash session.
scheduled_start | The expected start timestamp of a planned transport cash session.
school | The educational institution recorded for education/internship details.
scope | Whether the address-book contact is public or private, used with owner/company checks to control visibility.
screen | The screen identifier to which an unfinished user form draft belongs.
seat_assignment | Whether the trip’s sale flow selects a seat automatically or accepts manual selection.
seat_number | The numbered passenger seat assigned or temporarily held on a trip.
seats | The default seating capacity recorded for the vehicle model; actual trip seating comes from its seat-map snapshot.
seats_count | The number of usable numbered seats computed from the stored layout/snapshot.
seats_on_sale | The trip’s sales capacity limit; it is distinct from total physical seats and blocked-seat identifiers.
section | Whether a payslip line is an earning, employee deduction or employer charge.
sector | The sector/classification attached to a salary-grid category.
seen | The locally cached read/seen flag of an external mailbox message.
segments | The SMS segment count used for credit accounting; one displayed message can consume multiple segments.
sender_id | The SMS originator identifier supplied to the gateway, limited by the field’s length and provider rules.
sender_id_number | The sender’s identity-document number recorded for the parcel shipment.
sender_id_type | The type of identity document supplied by the parcel sender.
sender_name | The parcel sender’s name preserved in registration and shipment evidence.
sender_phone | The sender’s telephone number used for shipment contact/notifications.
sent_at | The recorded send timestamp for the message; provider submission is not proof that the recipient read it.
seq | The installment’s ordinal position within the loan repayment schedule.
settled_at | When the transport cash session was finally settled after closing/count controls.
share_capital | The company’s declared share capital stored for administrative/document identity.
shift_hours | The configured normal cash-session duration in hours for the branch.
short_name | The company’s abbreviated name/sigle used in compact identification.
show_generated_at | Whether supported printed documents include their generation timestamp.
show_page_numbers | Whether supported paged documents include page numbering.
show_qr | Whether supported ticket/receipt layouts show a QR code.
show_watermark | Whether supported documents show the configured watermark image.
site_name | The site/server name frozen on an audit event for traceability across instances.
size_bytes | The backup archive’s recorded size in bytes.
slogan | Company wording shown with the identity on supported document layouts.
sms_opt_out | Excludes this customer from promotional SMS population where the service applies opt-out filtering.
snippet | A short cached preview of an external email’s body.
sold_at | When the passenger-ticket sale/registration was recorded.
source_code | The producer’s accounting integration code mapped to a ledger account.
source_column | The incoming file column name/index selected by an import routine mapping.
specialty | The intern’s specialty/discipline recorded for the placement.
spouse_name | The employee’s spouse’s name retained in the personal dossier.
start_month | The YYYY-MM beginning of a previous employment experience.
start_period | The first YYYY-MM payroll month scheduled to recover this loan.
start_time | The beginning local time of a named transport time band.
started_on | The business start date of a vehicle intervention.
step_delay_years | The configured interval between personnel-grade/step advancement alerts in years.
step_label | The human-readable current stage of the module-update job.
stop_reason | The recorded reason the employment contract was ended.
stopped_on | The effective date on which the employment contract was stopped.
storage_quota_mb | The company storage allowance in megabytes used by platform storage controls.
storage_used_bytes | The module’s recorded storage usage in bytes, compared with its configured quota.
study_field | The intern’s field of study.
subject | The short subject/heading of the message or explanation request.
success | Whether the recorded authentication attempt succeeded.
suspend_reason | The reason retained when the employment contract is suspended.
suspension_date | The beginning date of an employee disciplinary suspension.
suspension_reason | The explanation retained when the operational trip is suspended.
synced_at | When the local change-log item was marked synchronized/acknowledged by the replication workflow.
system_code | A stable seeded HR expense-category identifier used by automated payment generation.
system_kind | Marks an accounting entry as a generated opening or closing entry, protected by special edit/closing rules.
tank_litres | The vehicle’s fuel-tank capacity in litres.
target_field | The model field/path to receive this import source column after its transformation.
task_kind | The allow-listed background-job handler identifier; payload alone cannot choose arbitrary executable code.
tax_regime | The configured tax-regime category attached to the accounting exercise.
taxable | Whether this earning participates in taxable payroll treatment, subject to the configured salary bases/rules.
terms | The configurable terms printed on a ticket’s reverse side.
thirteenth_month | The company setting enabling the configured thirteenth-month payroll treatment.
ticket_reverse | Whether supported ticket printing includes a reverse side.
ticket_width_mm | The configured ticket paper width in millimetres, distinct from legacy template pixel dimensions.
ticket_height_mm | The configured ticket paper height in millimetres.
to_name | The addressee’s display name recorded on the individual SMS.
to_phone | The recipient telephone number submitted to the SMS gateway.
to_repay | Whether the loan/advance is recoverable through deductions; false represents a gift with no repayment withholding.
token_hash | The hash of the reset/activation bearer token; the original token is not stored as recoverable plaintext here.
topic | The subject/topic of the internship placement.
total | The number of recipients included in this SMS campaign, not its financial amount.
total_credit | The stored sum of credit lines on the accounting entry, recomputed from its children.
total_debit | The stored sum of debit lines on the accounting entry, recomputed from its children.
trainer | The trainer/organization recorded for an employee training event.
trainer_contact | Contact details for the training provider.
transfer_date | The date from which the employee branch/department reassignment is intended to apply.
transform | The allow-listed conversion applied to a mapped import value; see the importer for supported transformation names.
transit_fee | The extra transit fee added to the fare/charged price according to the ticket/fare flow.
transport_fee | The commercial document’s additional transport charge included by its total calculation.
transport_mode | The travel/transport arrangement recorded for an employee mission.
trial_end_date | The employment contract’s trial/probation end date, used by contract checks and alerts.
trip_type | The fare/ticket classification as one-way or return journey.
type | The SMS-list population type selecting staff, customers, reservations, senders, recipients or manual contacts.
uid | The remote mailbox’s per-folder message UID used to identify cached messages.
unpaid_reservations_per_trip | The company default ceiling for unpaid reservations on a trip.
upgraded_at | When the installed module’s version was last upgraded.
used_at | When the reset/activation token was consumed; a used token must not be reused.
user_agent | The client/browser identifier captured for request/session audit evidence.
validity_days | The commercial quotation/offer validity duration in days.
vat_number | The company VAT identity stored for document/administrative display.
verdict | The predeparture checklist’s overall compliant/non-compliant outcome.
warranty_months | The article’s descriptive warranty duration in months.
watermark | The stored image used as a watermark by supported printed layouts.
website | The company website address stored in administrative/contact identity.
weekly_hours | The schedule’s reference weekly work-hour quantity used in HR/work-pattern context.
withdrawn_at | When the baggage withdrawal was recorded.
withdrawn_by_id_number | The identity-document number recorded when baggage was released.
''')
entries('''
module_code | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code.
module | The producer module identifier selected for accounting integration. Legacy import codes remain stored values even when display brands change.
source_type | The originating business-record type used with source_id to trace a generated payroll payment/line; this pair is an application-level reference rather than an enforced foreign key.
source_id | The originating record UUID paired with source_type. The service must resolve and scope it; the database cannot enforce a generic type/UUID pair as one foreign key.
source_ref | A producer-supplied business reference used to trace the originating transaction. It is a text reference, not an enforced relationship.
object_type | The application/model discriminator used with object_id to identify the affected/attached record across modules.
object_id | The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key.
username | The account login name or a snapshot of that name in security/audit evidence, according to the owning model.
ip | The client/network address recorded for security/request traceability. It is evidence of the observed connection, not guaranteed physical location.
title | A short title used to identify this task/message/training/shift. Person/account civility fields use the model-specific explanation below.
key | A named configuration/preference/sequence identifier. The owning model’s unique constraint defines whether it is per user, company or object type.
mode | The workflow mode selecting how the owning operation is processed. The exact stored codes and meanings are listed below.
padding | The minimum digit width used to zero-pad numbers from this sequence.
side | The debit/credit or movement direction selected by the owning accounting/commercial workflow.
required | Whether this template flow must be provided when an entry is checked against the model.
allowed_accounts | Comma-separated ledger account numbers/prefixes accepted by this journal/template flow. This text restricts account selection; it is not a list of Account foreign keys.
posting_mode | Whether the journal is intended for manual entries or producer-driven automatic posting.
edit_mode | Whether a template allows free line editing or controls its lines according to its configured flows.
required_documents | The expected supporting-document descriptions, one per line, used when checking entry evidence.
class_digit | The first digit derived from the ledger account number, used to group accounts by class.
journal_number | The journal/year voucher number assigned through validation, distinct from the global accounting entry number.
post_final_only | Restricts posting to final/leaf accounts when accounting eligibility is checked.
require_balance | Compatibility/settings flag for balanced posting. The current entry validation and model guards require equal debit/credit and at least two lines; turning off a stored flag is not a safe bypass.
allow_out_of_year | Configured permission for dates outside the normal open-exercise selection policy, subject to accounting service checks.
allow_edit_validated | Allows the save-entry service to invalidate/rewrite/revalidate an ordinary validated entry with traceability. It does not permit editing protected system entries or bypassing a closed exercise.
auto_validate_imports | Requests validation after import creation; individual rejected entries can leave the batch partially validated.
require_attachment | Requires supporting attachment evidence during accounting validation according to the service’s checks.
account_profit | The configured ledger account number used to close a profitable exercise.
account_loss | The configured ledger account number used to close a loss-making exercise.
account_retained_credit | The configured retained-earnings credit-side account used in year-end carryforward.
account_retained_debit | The configured retained-earnings debit-side account used in year-end carryforward.
cash_alert_threshold | The configured XAF cash-balance threshold used by accounting dashboard alerts.
result_amount | The result amount captured by the exercise closing workflow, rather than a live recalculation property.
account | The destination ledger account number/prefix mapped to a producer code. It is text resolved against the chart of accounts during import.
debit | The debit-side amount posted by this entry line. Database constraints require a positive amount on exactly one side of a posting line.
credit | The credit-side amount posted by this entry line. Database constraints require a positive amount on exactly one side of a posting line.
source_hash | The accounting import fingerprint used to detect a repeated producer/module/type/branch/date-range selection; overlap checks provide an additional control.
action | The action/screen-control identifier being selected or recorded by the audit system.
function | The recorded function/verb identifier identifying what happened in the audit event.
replication | The configured audit-trigger direction classification: none, send, receive or both. It is not the model synchronization registry itself.
replication_out | Whether this audit event is marked as involving an outbound replication action.
replication_in | Whether this audit event is marked as involving an inbound replication action.
request_id | A correlation identifier linking the audit event to its request context.
url | The request or remote site address retained by this model; model context distinguishes an audit URL from a replication endpoint.
expires | Whether expiry/shelf-life tracking applies to this article’s stock lots.
excise_liable | Whether the article participates in configured excise-duty calculations.
matched_at | When the statement line was matched to an existing financial movement.
precompte_registered | The configured prepayment/withholding percentage proposed for registered commercial partners.
precompte_unregistered | The configured prepayment/withholding percentage proposed for unregistered commercial partners.
excise_rate | The configured/snapshotted excise-duty percentage used by commercial total calculation.
default_payment_days | The company default payment delay proposed when commercial terms do not supply another value.
default_credit_limit | The default customer-credit ceiling proposed by commercial setup.
allow_over_limit | The company setting permitting credit-limit overrides where the commercial service allows them and the user has the required authority.
allow_negative_stock | The company setting allowing stock operations to leave a negative quantity, subject to workflow validation.
stock_alerts | Enables the configured commercial low-stock alert behavior.
default_location | The default physical location text proposed for stored stock lots.
counted_at | When a physical cash count was performed/recorded.
counted_total | The physical amount computed from the denomination quantities entered in this count.
book_balance | The account’s expected ledger balance captured for comparison at counting time.
gap | The difference between counted and expected cash. The owning counting service defines its sign and any approved adjustment operation.
event | The subscription contract lifecycle action recorded at this effective date.
direction | The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions.
discount_type | Whether the commercial document’s primary discount is interpreted as a percentage or fixed amount.
discount | The primary document-discount input, interpreted according to discount_type.
rebate_rate | The additional commercial rebate percentage applied by the document total calculation.
cash_discount_rate | The cash/early-payment discount percentage applied by the document total calculation.
precompte_rate | The prepayment/withholding percentage snapshotted on the commercial document for its total calculation.
abatement_rate | The commercial abatement percentage applied by the document calculation where supported.
stock_moved | The workflow marker indicating that this delivery/return already produced its stock effect; used to prevent applying the same effect twice.
contract_type | For a subscription document, the prepaid/postpaid billing basis; this scalar is distinct from the HR ContractType relationship.
periodicity | The recurrence unit used by the subscription contract to generate billing periods.
reference_date | The subscription’s anchor date used to align generated billing periods.
invoice_offset_days | The configured day offset used when dating/generating subscription invoices relative to their billing period.
exported_at | The recorded accounting-export/integration marker on the commercial document. Creating a document alone does not guarantee a validated ledger entry.
net_ht | The commercial document’s calculated net amount excluding tax after its applicable discounts/rebates.
discount_amount | The monetary result of the primary document discount calculation.
rebate_amount | The monetary result of the document rebate calculation.
cash_discount_amount | The monetary result of the cash-discount calculation.
excise_amount | The calculated commercial excise-duty amount.
vat_amount | The calculated VAT amount on the commercial document.
precompte_amount | The calculated commercial prepayment/withholding amount.
total_ttc | The calculated commercial document total including applicable taxes/charges, before considering payments already allocated.
line_discount_rate | The discount percentage applied to this commercial document line.
line_total | The calculated amount for this line after its line discount, before document-level adjustments.
qty_delivered | The quantity already fulfilled through linked delivery/receipt lines, used to compute the remaining quantity convertible from the source.
qty_returned | The quantity already returned through linked return lines, used to prevent returning more than the eligible quantity.
credit_limit | The customer/supplier’s configured credit ceiling checked by relevant commercial validation.
counter_customer | Marks the generic walk-in customer used by the point-of-sale flow rather than a specifically identified customer account.
cash_total | The cash-paid portion summarized for the point-of-sale session.
credit_total | The on-credit portion summarized for the point-of-sale session.
bank_fee | The bank/payment charges recorded with a settlement, separate from the principal applied to invoices.
withholding | The retained/withheld part recorded with the settlement, separate from the actual bank/cash amount.
request_key | The client request idempotency key used to recognize a repeated settlement submission.
request_hash | A fingerprint of settlement request contents, used to reject reusing an idempotency key for different data.
qty_on_hand | The current on-hand quantity for this article/packaging lot and warehouse/location combination.
margin | The stock movement’s recorded margin, derived from its relevant cost/price inputs.
stock_before | The lot quantity captured immediately before this movement.
stock_after | The lot quantity captured immediately after this movement.
from_qty | The quantity of the input article consumed by a stock transformation.
to_qty | The quantity of the output article produced by a stock transformation.
model | Django’s lower-case model identifier paired with app_label in ContentType.
business_activity | The company’s described business activity printed/stored with its legal identity.
lock_after_minutes | The inactivity duration in minutes after which a tracked application session requires password unlock.
default_language | The company’s printed-document language. The user’s interface language is configured independently.
timezone | The configured time zone used to interpret/display local dates and times; timestamps remain timezone-aware under the application settings.
replication_server_name | The descriptive local replication server/site name used in supervision/audit context.
replication_url | The configured remote replication address; actual registered site and authentication checks still govern synchronization.
replication_site_code | The configured identifier used to distinguish the local replication site.
replication_secret_enc | The encrypted shared synchronization credential. Documentation reads only its declaration, never its stored secret value.
delivered_count | The parcel pieces already handed over to recipients, distinct from pieces merely received at destination.
damaged_count | The parcel pieces recorded as damaged during destination reception.
delivered_at | When a delivery/handover completion timestamp was recorded for the parcel.
delivered_to_name | The recipient name retained on the parcel’s latest/final handover summary; individual handovers have their own rows.
delivered_to_id_number | The recipient identity number retained on the parcel’s handover summary.
width_px | The legacy template canvas width in pixels. Paper-specific output sizes are also configurable in PrintSettings in millimetres.
height_px | The legacy template canvas height in pixels. It is not a millimetre paper dimension.
ink_color | The hexadecimal text/ink color used by supported printed layouts.
accent_color | The hexadecimal accent color used by supported printed layouts.
band_color | The hexadecimal heading/band color used by supported printed layouts.
detachable_stub | Whether supported ticket layouts include a detachable stub.
parcel_terms | The configurable conditions printed on parcel receipts.
baggage_note | The configurable note printed on baggage tickets/labels.
mandatory | Whether vehicle documents of this type are mandatory for the relevant departure-compliance checks.
cost | The recorded vehicle-intervention cost; recording it is distinct from validating a treasury payment.
catalog_value | The vehicle’s recorded reference/catalogue value, distinct from acquisition and residual values.
attribution | Whether the earning/deduction is applied automatically by payroll rules or requires manual assignment.
pay_kind | The remuneration basis (monthly/hourly/daily/weekly/task) determining how the salary amount is interpreted.
applied_on_contract | Records whether the dated HR decision has actually changed the employment contract, distinct from merely saving/approving the decision record.
leave_days_per_month | The configured/accruing leave entitlement in days per month for the company/contract.
leave_allowance_pct | The percentage used to value the employee’s leave allowance under the configured calculation method.
months | The configured duration in months for the contract category or loan repayment schedule; the owning model distinguishes duration from a calendar-month number.
min_salary | The minimum base remuneration configured for this salary-grid category.
ceiling | The maximum amount permitted in this named salary calculation base before applying its downstream deductions.
leave_type | The category of employee leave request, used by its entitlement/approval rules.
order_no | The mission order/reference number used to identify the employee’s authorized business trip.
level | The intern’s educational level recorded with the placement.
loan_date | The business date of the employee loan/advance.
installment | The scheduled monthly repayment amount for the loan, computed/checked with principal, interest, prior repayment and duration.
paid_days | The number of payable days used in this payslip’s salary/proration calculation.
base_amount | The base salary amount calculated for this payslip, after the relevant period/proration logic.
allowances_amount | The total calculated earning/benefit additions on the payslip.
cnps_base | The social-security contribution base captured on the payslip after configured base/cap calculation.
taxable_base | The income-taxable salary base captured on the payslip.
irpp | The income-tax withholding result captured by payroll calculation; the model does not establish the legally applicable formula.
employee_deductions | The total amounts deducted from the employee’s gross remuneration.
employer_charges | The employer-side contribution/charge total, separate from employee deductions.
net | The employee’s calculated net payable amount after employee-side deductions.
employer_cost | The employer’s calculated total payroll cost including employer-side charges.
settlement_status | The payslip payment state, separate from its simulated/validated/closed payroll approval state.
computed_at | When this payslip calculation result was produced.
base | The monetary calculation base shown for this payslip line, separate from its final employee/employer amounts.
employee_amount | The line amount affecting the employee’s earnings or deductions.
employer_amount | The line amount representing the employer’s contribution/charge.
line_count | The number of output lines stored in this declaration-file generation result.
payslips_created | The number of payslips recorded as created by the simulation run.
dedupe_key | The stable job identity used to avoid enqueuing duplicate background work for the same requested operation.
attempts | How many times processing of the background job has been attempted.
lock_token | The worker-claim identity used to guard ownership of a background-job lease; it is not a user login token.
lease_expires_at | When a worker’s temporary claim on the job expires so abandoned work can be retried.
module_version | The module version represented by this backup archive.
file_path | The storage path of the backup archive; it references a file rather than containing the backup bytes in the database.
checksum_sha256 | The SHA-256 digest used to verify the backup archive’s integrity.
encryption_key_id | The identifier of the encryption key needed for the archive, not the key material itself.
legal_hold | Prevents routine backup removal where the retention workflow honors the hold.
has_api_access | Commercial offer metadata advertising API access; it is not an authorization token or a substitute for signed/licensed access checks.
semver | The installed module’s semantic version used when evaluating updates and package compatibility.
licence_key_enc | The encrypted signed module licence payload; licence verification, not the commercial offer row, determines licensed access.
licence_expires_on | The expiry date extracted/stored for the installed module’s licence.
licence_max_users | The user-count limit supplied by the installed module’s signed licence.
licence_max_branches | The branch-count limit supplied by the installed module’s signed licence.
backup_data_every | The configured recurrence for module data backups; the stored format/choices below show the supported intervals.
backup_files_every | The configured recurrence for module attachment/file backups.
quota_max_mb | The configured maximum module storage allocation in megabytes.
quota_alert_mb | The configured module storage-usage warning threshold in megabytes.
freed_bytes | The number of storage bytes recorded as reclaimed by a maintenance run.
from_version | The installed semantic version before the update attempt.
to_version | The semantic version targeted by the module update attempt.
log | The progress/diagnostic text retained by the module-update operation.
granted_at | When explicit instance-local platform-operator authority was granted.
credential_fingerprint | A fingerprint identifying the credential associated with the operator grant; it is not that credential’s secret.
provider | Selects no SMS transport or the configured HTTP gateway. Saving an HTTP provider can dispatch messages already queued by the service.
api_token_enc | The encrypted SMS gateway API credential used to authorize external submissions.
balance | The application’s SMS segment-credit balance; it does not independently prove credit exists at the external provider.
sent | The campaign’s recorded count of successfully submitted/sent messages, not proof that recipients read them.
failed | The campaign’s recorded count of failed message attempts.
period_field | Selects which date of the population source is used by a dynamic SMS list’s date filters.
contacts_text | Manual recipient entries, one per line in the accepted name/telephone format, used for a manual SMS distribution list.
auto_event | The business-event identifier used to select/trace an automatic SMS template or message.
provider_message_id | The external SMS gateway’s returned message identifier used for provider tracing.
balance_before | The application SMS-credit balance captured immediately before the top-up.
balance_after | The application SMS-credit balance captured immediately after the top-up.
amount_paid | The payment amount recorded as evidence for this application SMS-credit top-up; this field alone does not execute a provider purchase.
entity | The registered Django model label associated with a replicated change/conflict.
op | The replicated row operation code, such as upsert or deletion marker, interpreted by the sync apply service.
local_version | The local row revision compared with the incoming version when a synchronization conflict is recorded.
pull_cursor | The last central ChangeLog position acknowledged by this agency’s pull process.
is_central | Marks this configured replication site as the central/master site.
trip_id | The remote trip identifier carried by an online booking job; it is a UUID payload reference, not a local Trip foreign key.
passenger_name | The passenger name frozen on the ticket or online booking request.
passenger_phone | The booking requester/passenger’s contact telephone number.
passenger_email | The booking requester/passenger’s contact email address.
payment_method | The online booking request’s selected payment method; the relay job does not itself establish that payment succeeded.
payment_phone | The payment-related telephone number supplied with the online booking request.
fare_currency | The currency code of the fare selected when the ticket was sold.
fare_exchange_rate | The exchange-rate factor captured at ticket sale so later currency-rate changes do not silently reprice that ticket.
fare_amount | The fare component of the ticket’s charged amount, separate from its transit fee.
points_one_way | The loyalty points awarded for an eligible one-way ticket under this rule/default.
points_return | The loyalty points awarded for an eligible outward/return ticket under this rule/default.
points_for_gift | The point cost/threshold configured for a loyalty reward redemption.
label_en | The parcel/baggage category’s English display label, separate from its source-language label.
applies_to | Restricts the category to baggage, parcels or both.
loyalty_enabled | Enables the transport loyalty-points workflow.
archiving_enabled | Enables the configured transport archiving policy; the per-record age thresholds are separate settings.
label_session_open | The wording used to describe/open cash sessions in the configured transport workflow.
label_session_close | The wording used to describe/close cash sessions in the configured transport workflow.
surplus_tolerance | The allowed positive cash discrepancy before the configured explanation/control policy is triggered.
shortage_tolerance | The allowed cash shortage before the configured explanation/control policy is triggered.
explanation_due_hours | The default response deadline in hours for generated cash-explanation requests.
subject_surplus | The subject proposed for an explanation request about a cash surplus.
subject_shortage | The subject proposed for an explanation request about a cash shortage.
auto_print_ticket | The transport policy requesting automatic ticket printing after a successful sale.
auto_sms | Enables relevant automatic transport SMS generation; delivery still depends on gateway configuration, credit and dispatch results.
ticket_expiry_days | The default ticket-validity duration in days used to compute its expiration.
departure_delay_hours | The configured delay in hours used by automatic departure-state handling.
arrival_delay_hours | The configured delay in hours used by automatic arrival-state handling.
late_tolerance_minutes | The tolerated lateness in minutes used by relevant trip/passenger timing controls.
release_unpaid_minutes | The unpaid-reservation release delay in minutes. Blank/null can fall back to the configured tolerated-lateness rule where implemented.
default_transit_fee | The default extra transit amount proposed in ticket pricing when the fare does not override it.
free_baggage_kg | The baggage-weight allowance covered before configured extra-weight/piece pricing applies.
predeparture_check_required | Requires the departure-compliance check before the trip can start, subject to the authorized override workflow.
driver_required | Requires an eligible driver in the trip crew for the relevant departure checks.
courier_vat_rate | The VAT percentage configured for parcel/baggage accounting calculations.
penalty_over_24h | The configured ticket-cancellation deduction percentage for the more-than-24-hours timing band.
penalty_under_24h | The configured ticket-cancellation deduction percentage for the less-than-24-hours timing band.
penalty_after_departure | The configured ticket-cancellation deduction percentage for the after-departure timing band where cancellation is allowed.
parcel_price_per_kg | The base per-kilogram rate used by configured parcel pricing.
parcel_value_rate | The declared-value percentage/component used in configured parcel pricing.
parcel_long_distance_km | The route-distance threshold in kilometres used for the long-distance parcel pricing adjustment.
parcel_long_distance_factor | The multiplier applied when a parcel route meets the configured long-distance condition.
baggage_extra_piece_price | The configured extra-piece charge used by baggage pricing.
total_tickets | The session’s recorded ticket-collection total, derived from collection events rather than simply counting paid-ticket rows.
total_baggage | The session’s recorded baggage-collection total.
total_parcels | The session’s recorded parcel/delivery collection total according to the session calculation.
total_expenses | The session’s recorded validated expense total.
total_receipts | The session’s recorded additional receipt total.
total_non_cash | The session’s recorded non-cash collection total, separated from cash counted at closing.
theoretical_balance | The expected cash balance computed from opening float and eligible session cash movements.
counted_balance | The actual cash amount declared by the session’s denomination/other-value count.
nature | The treasury account’s operational role (principal, counter, branch, third party or deposit), distinct from cash/bank/Mobile Money kind.
use_deposit | Whether the shared treasury account is offered/allowed for commercial deposit operations.
use_sale | Whether the shared treasury account is offered/allowed for commercial sales receipts.
use_purchase | Whether the shared treasury account is offered/allowed for commercial purchase payments.
use_misc | Whether the shared treasury account is offered/allowed for commercial miscellaneous operations.
closed | The cash-account closure marker maintained by its point-of-sale/treasury workflow; it differs from disabling the reference with active.
partial_withdrawal | Whether the branch permits releasing part of a received parcel’s remaining pieces instead of requiring the complete balance.
checked_at | When the predeparture checklist result was recorded.
forced | Records an authorized departure override despite a non-compliant check; it does not silently erase the blocking findings.
status_mode | Whether trip-state transitions can be driven automatically or require manual operational actions.
road_fee_mode | Whether road-fee movements are generated automatically at the applicable trip transition or handled manually.
delay_minutes | The trip’s recorded planned delay duration; it can produce a late display state without replacing the stored lifecycle status.
delay_reason | The explanation recorded for delaying the trip.
arrived_at | When the trip was recorded as actually arrived.
cancelled_at | When the trip cancellation was recorded.
''')
# Settings retain data, while their consumers determine enforcement.
define('hr.HrSettings',{
'matricule_mode':'Selects automatic or manual assignment of employee matricules.',
'matricule_format':'The personnel-number pattern. A {0000}-style block is replaced with the allocated number.',
'matricule_size':'The configured personnel-number digit width, within the declared bounds.',
'matricule_last':'The last personnel number allocated; setup validation prevents lowering it beneath existing matching matricules.',
'period_first_day':'The day of month from which company payroll periods begin; the service derives period dates from it.',
'cnps_ceiling':'The configured maximum social-security contribution base in XAF; it is not a statement that this default is the current legal ceiling.',
'auto_base_salary':'Requests use of the configured salary-grid base-salary defaults in the HR/payroll workflow.',
'use_salary_grid':'Enables salary-category minimum checks; below-minimum contracts/changes are blocked by the relevant HR checks.',
'ot_rate_holiday':'The configured overtime increment percentage for registered non-working/public-holiday days.',
'ot_rate_sunday':'The configured overtime increment percentage for Sundays.',
'ot_rate_night':'The configured overtime increment percentage for hours classified as night work.',
'leave_ref_month':'The reference month used by the company annual-leave policy.',
'leave_enjoy_after_months':'The configured employment duration in months before annual-leave enjoyment is eligible.',
'leave_allowance_method':'Chooses current-salary valuation or the average SALCONGE base from closed payslips over the reference history; the implemented average method falls back to current salary when history is absent.',
'loan_max_ratio':'The configured fraction of base salary used to limit loan/payroll recovery. This is a ratio, for example 0.3333, rather than a percentage input of 33.33.',
'sod_payroll_payment':'Separates payroll approval from disbursement approval: the user who validated a month’s payslips cannot validate their payroll payment when this control applies.',
})
for field,subject in {'report_absences':'absences','report_leaves':'leave','report_missions':'missions','report_trainings':'training','report_holidays':'registered non-working days'}.items():
 define('hr.HrSettings',{field:f'Controls whether {subject} appear in the configured attendance report.'})
for field,subject,unit in [('notif_contract_end_days','contract-end','days'),('notif_trial_end_days','trial-period end','days'),('notif_birthday_days','birthday','days'),('notif_doc_expiry_days','personnel-document expiry','days'),('notif_leave_start_days','leave-start','days'),('notif_retirement_months','retirement','months'),('notif_step_days','grade/step advancement','days')]:
 define('hr.HrSettings',{field:f'The configured warning lead time in {unit} for {subject} alerts.'})
for module,name,field in [('core','CompanySettingsVersion','data'),('hr','HrSettingsVersion','data'),('business','BizSettingsVersion','data'),('accounting','AccountingSettingsVersion','data')]:
 define(module+'.'+name,{field:'The serialized settings values captured at this saved revision, so later configuration changes can be compared with their historical state.'})
for model in ['documents.DocumentTemplateVersion','hr.RuleVersion']:
 define(model,{'version':'The saved revision number of this historical template/formula snapshot; it is not a mutable BaseModel row-version counter.'})
define('sync.ChangeLog',{'version':'The changed row’s updated_at timestamp used for replication conflict ordering. Despite the name, this is a DateTimeField, not the integer BaseModel.version counter.',
'payload':'The serialized full-row snapshot for an upsert. It carries fields/relationship identifiers allowed by the sync serializer; the delete operation carries identity/deletion context instead.'})
define('sync.SyncConflict',{'local_version':'The local row’s timestamp used in conflict comparison, not its integer revision counter.',
'remote_version':'The incoming row’s timestamp used in conflict comparison.',
'details':'Structured diagnostic context saved for the conflict, such as the relevant change and resolution details; this is evidence, not a second authoritative business row.'})
define('audit.AuditEvent',{
'replication_out':'The recorded outbound replication state (NONE, PENDING, SENT or FAILED); this is a status code rather than a boolean flag.',
'replication_in':'The recorded inbound replication state (NONE or RECEIVED); this is a status code rather than a boolean flag.',
'params':'Structured request/action parameters captured for traceability. Sensitive-value redaction is handled by the audit service, not by JSONField itself.',
'response':'Structured response/outcome metadata captured for the audited action.',
'queries':'Optional diagnostic query text retained by the audit workflow; it is not executed from this field.',
'diff':'A structured before/after change description attached to the event where the emitting workflow supplies one.',
})
define('audit.AuditTrigger',{'functions':'A list of action-verb codes such as create, edit or valid for which this module/action trigger should emit audit records.'})
define('core.Draft',{'data':'The unfinished form’s submitted field values, preserved so the same user can resume this screen. These are not yet a validated business record.',
'object_id':'The existing record being edited by the draft, if any; an empty value can represent a draft for a new record.'})
define('core.ExchangeRate',{'rate':'The conversion factor from this currency to the company-local monetary basis. A local currency is treated as one by Currency.rate.',
'source':'Whether the dated rate was entered manually or obtained through the configured BEAC source.'})
define('espace.UserPreference',{'key':'The preference name identifying this setting within the user’s preference records.',
'value':'The JSON value for that named preference; its structure is defined by the feature reading key, so a single fixed schema cannot describe all preference values.'})
define('espace.Task',{'priority':'The personal task’s priority code used to order/emphasize planned work; it is not transport-rule selection priority.'})
define('fleet.Partner',{'retention_rate':'The percentage of an external fleet partner’s revenue retained by the company, used as an input to trip revenue calculations.'})
define('fleet.Vehicle',{
'retention_rate':'The vehicle’s legacy/default company revenue-retention percentage, used by the applicable commission fallback logic.',
 'ticket_retention_rate':'The vehicle-specific company retention percentage for ticket revenue, when supplied.',
 'parcel_retention_rate':'The vehicle-specific company retention percentage for parcel revenue, when supplied.',
 'baggage_retention_rate':'The vehicle-specific company retention percentage for baggage revenue, when supplied.',
})
define('fleet.InterventionType',{'category':'Whether this intervention type represents service, a contract, or both, used for fleet classification.'})
define('transport.SeatMap',{'layout':'The normalized seating grid. Rows/cells encode numbered seats and non-seat cells such as aisle, driver and door; normalization renumbers usable seats in reading order.'})
define('trips.Trip',{
'seat_layout':'A copy of the seat-map layout frozen for this particular trip so later edits to the reusable map do not silently change sold/blocked seats.',
'revenue_rates':'A saved mapping for TICKET, PARCEL and BAGGAGE retention percentages, populated from the effective vehicle/rule context by the trip service.',
'blocked_seats':'A JSON list of numbered seats excluded from normal sale on this trip.',
'retention_rate':'An optional trip-specific company-retention percentage used in the trip’s commission/rate selection logic.',
'departs_at':'The actual trip’s scheduled departure date and time, used for sales windows, timing rules and reports.',
'arrives_at':'The actual trip’s scheduled arrival date and time; actual arrival is recorded separately in arrived_at.',
})
define('trips.ScheduleSlot',{
'weekdays':'A list of weekday numbers, Monday=1 through Sunday=7, on which the recurring plan generates trips.',
'departs_at':'The recurring plan’s local departure time of day; individual trips add a concrete date.',
'arrives_at':'The recurring plan’s local arrival time of day, interpreted by trip generation with the relevant journey date.',
})
for model in ['trips.RuleCriteria','trips.CommissionRule','trips.RoadFeeRule']:
 define(model,{'priority':'The rule’s selection priority; a smaller number has higher priority. Other match criteria/specificity determine which eligible rule is selected.'})
define('transport.LoyaltyRule',{'priority':'The loyalty-rule selection order: smaller numbers win, then the most recent applicable start date.'})
define('trips.PredepartureCheck',{
'items':'The recorded checklist item results submitted/evaluated for this departure check.',
'blocking_items':'The list of failed mandatory checks that block ordinary departure.',
'warning_items':'The list of findings presented as warnings rather than ordinary blocking checks.',
})
define('trips.TripEvent',{'payload':'Structured details supplied by the event producer, such as previous/new trip or transfer context; event kind determines its schema.'})
define('treasury.CashSession',{
'count_snapshot':'The denomination/other-value catalogue frozen at counting time, used to interpret count_lines even if counting references change later.',
'count_lines':'A mapping from denomination/other-value code to the counted integer quantity/value accepted by the counting service; the frozen count_snapshot supplies its interpretation.',
})
define('business.CashCount',{'counts':'The denomination-code to count mapping entered for this physical cash count; counted_total is calculated from these quantities.'})
define('business.StockCount',{'lines':'The stored physical-count rows and their quantities/lot context used to compare counted stock with theoretical stock. Review the count service before editing its JSON shape.'})
define('business.Document',{'advance':'The advance payment entered while preparing the commercial document; linked advance_treasury/advance_operation trace the actual financial effect.',
'gross':'The calculated gross commercial line amount before document-level discounts, rebates and taxes.',
'period':'Not used as a scalar field on this model; subscription periods are represented by period_start/period_end.'})
# Remove the explanatory non-field from the override catalogue.
OVERRIDES.pop('business.Document.period')
define('business.DocumentLine',{'source_line':'The preceding document line from which this line was converted, preserving fulfillment/return lineage and remaining-quantity checks.'})
define('payroll.Loan',{'advance':'The amount already repaid before the scheduled loan recovery begins. It is subtracted from the outstanding debt; it is not a new cash disbursement.'})
define('payroll.Payslip',{
'gross':'The calculated gross payroll amount, distinct from commercial gross sales and from employee net pay.',
'bases':'The named salary-calculation bases captured for this payslip (for example configured tax/social bases), allowing reports/rules to read the same simulation result.',
})
define('payroll.PayRun',{
'filters':'The branch/contract-type and other supported selection criteria for this simulation run; these determine which contracts are calculated.',
'settings_snapshot':'The company HR/payroll settings frozen for the run, preserving the policy inputs used at calculation time.',
'config_snapshot':'The calculation configuration/rules/base/item snapshot frozen for the run so later configuration changes can be distinguished from historical calculations.',
'warnings':'A list of non-fatal calculation/contract findings raised by the run. DONE does not mean this list is empty or that payroll has been approved.',
})
define('payroll.Payment',{
'beneficiary_kind':'Selects whether this disbursement is for an individual employee, HR partner, grouped payroll or an explicitly named other beneficiary.',
'beneficiary_label':'The descriptive beneficiary identity used when no linked employee/HR partner supplies the displayed name.',
})
define('payroll.DipeDeclaration',{
'params':'The declaration-generation inputs (period/employer/registration and format parameters) retained with the produced file.',
'content':'The generated declaration text itself, retained for later download/review. Storing it does not submit it to an external authority.',
'line_count':'The number of generated declaration output lines.',
 'totals':'The aggregate declaration amounts/counts retained alongside the generated file for reconciliation.',
})
define('accounting.FiscalYear',{'snapshot':'The closing workflow’s stored account/result summary for the exercise, used to preserve closure evidence alongside generated opening/closing entries.'})
define('accounting.ImportBatch',{'report':'The structured import/validation outcome, including counts and rejected-operation errors. This explains a PARTIAL batch without recollecting source payments.'})
define('dataio.ImportJob',{'preview':'The structured source-data preview and row-validation findings produced before commit.',
'report':'The human-readable import result/error report retained after validation or execution.',
'mode':'Chooses importing valid rows only or all-or-nothing behavior when an error occurs, according to the importer’s transaction handling.'})
define('dataio.ExportJob',{'filters':'The requested export selection criteria retained with this export record.',
'rows':'The number of rows recorded as exported; it is a count, not a file or serialized row list.'})
define('dataio.ImportRoutine',{
'headers':'The ordered input-column header specification. The model helper accepts comma/semicolon-separated names and trims whitespace.',
'parent_tables':'Comma-separated parent-table identifiers used by supported natural-key resolution in imports.',
'child_tables':'The related child-table identifiers configured for the routine; actual support depends on deployed importer targets.',
'defaults':'Text assignments such as table.field=value, with supported values/constants including now(), current_user and current_branch. These are parsed by the importer, not arbitrary Python code.',
})
for model in ['documents.DocumentTemplate','documents.DocumentTemplateVersion']:
 define(model,{'source':'The editable/saved HTML template source used to render this document type’s supplied properties. It is document markup, not a payroll formula or executable arbitrary server code.',
'params':'Semicolon-separated key=value output options, such as orientation and margins. DocumentTemplate.params_dict parses this text; these are not JSON parameters.'})
define('documents.DocumentTemplate',{'doc_type':'The document-rendering type key used to match this layout to tickets, payslips, receipts or reports and their available property context.'})
define('documents.PrintSettings',{
'agencies':'The printed branch/address list, stored as a list of name/address/phone objects for supported ticket reverse layouts; it is not a set of core.Branch foreign keys.',
'trip_signatures':'The configurable signature-label entries used on supported trip documents.',
'courier_signatures':'The configurable signature-label entries used on supported parcel/baggage documents.',
'paper_sizes':'A mapping from document type code to width/height in millimetres. A zero height represents a thermal roll where the print service supports it.',
})
define('hr.WorkSchedule',{'slots':'The weekly daily time-slot mapping, with local intervals such as 08h00-12h00. It supplies the detailed working pattern in addition to weekly_hours.'})
define('hr.Scale',{'brackets':'An ordered list of threshold rows using low, high, rate and index values. Scale calculation applies the configured progressive/flat logic; boundaries and continuity are checked in its editor/service.'})
for model in ['hr.CareerMove','hr.Transfer']:
 define(model,{'previous_values':'The contract-field snapshot captured immediately before applying this dated HR decision. Invalidation uses it to restore the prior assignment/compensation where allowed.'})
for model in ['hr.Rule','hr.RuleVersion']:
 define(model,{'source':'The restricted payroll-formula source interpreted by apps.hr.rules. It uses the supported variables/operators/functions rather than executing unrestricted Python/JavaScript.',
'params':'The named formula-parameter configuration parsed by the HR rule engine; supported syntax and values are defined by parse_params and the formula editor.'})
define('hr.Deduction',{'depends_on':'The code/expression reference for a dependent deduction calculation, distinct from the SalaryBase foreign key. The payroll engine resolves the configured dependency.',
'params':'Additional parameters for the deduction’s formula/calculation, interpreted by the restricted payroll engine.'})
define('hr.PersonDocument',{'doc_type':'The HR dossier document category, such as identity, contract or qualification evidence; it is distinct from a printable document-layout type.'})
define('hr.Absence',{'days':'The absence’s recorded number of days used by pay/leave treatment.',
'charged_to_leave':'Whether the absence reduces the employee’s leave entitlement.',
'paid':'Whether the absence is treated as paid time by the relevant payroll/event logic.'})
define('hr.LeavePermission',{'days':'The configured allowed/default day quantity for this permission type.'})
define('hr.LeaveRequest',{'days':'The requested/calculated leave-day count used for entitlement and allowance handling. The current calendar excludes Sundays and registered non-working days; Saturdays count.',
'allowance':'The recorded leave-allowance amount calculated/approved for this request; disbursement is a separate payment workflow.'})
define('hr.Suspension',{'days':'The duration of the employee suspension in days, checked against the configured maximum.',
'details':'The factual explanation supporting the suspension, separate from its coded reason and status.'})
define('iam.User',{
'password':'Django’s salted encoded password hash, managed through set_password/check_password. It is not a plaintext/recoverable password.',
'person_id':'An optional raw HR Person UUID used by self-service employee matching. This is not a ForeignKey; matching also considers employee_no or a unique work_email when the explicit link is absent.',
'employee_no':'The HR employee number used to associate the login account with its personnel dossier, separate from username.',
'username':'The unique application login identifier used by authentication; work email can be an alternative through the configured backend.',
'failed_logins':'The account’s consecutive/recorded authentication-failure counter used by the locking policy.',
})
for model in ['iam.User','ticketing.Customer']:
 define(model,{'title':'The person’s civility/honorific code, such as Monsieur/Madame. It is not a job title or message title.'})
define('iam.FunctionCatalog',{'menu_path':'The catalogue navigation/menu path used to organize function permissions; it is not a permission grant by itself.'})
define('iam.PasswordHistory',{'hash':'A prior encoded password hash retained for password-reuse comparisons; never a recoverable old password.'})
define('iam.PasswordResetToken',{'purpose':'Distinguishes a password-reset token from an activation token so the consumer applies the appropriate account workflow.'})
define('iam.UserSession',{'session_key_hash':'A one-way digest identifying the Django session without storing its raw bearer session key here.'})
define('messagerie.MailAccount',{'password_enc':'The encrypted mailbox credential used by incoming/outgoing mail clients. It must be decrypted only by the authorized connection service, never copied as plaintext into documentation.'})
define('messagerie.MailMessage',{'folder':'The remote mailbox folder identifier/name used with UID to distinguish cached messages.',
'from_addr':'The email sender’s address/header identity.',
'to_addrs':'The stored To recipient address list for the external email.',
'cc_addrs':'The stored carbon-copy recipient address list for the external email.',
'bcc_addrs':'The stored blind-carbon-copy address list where available to the account; it must not be exposed to unrelated recipients.'})
define('messagerie.MailServer',{
'in_protocol':'Selects IMAP or POP for incoming-mail retrieval.',
'in_host':'The incoming-mail server hostname.',
'in_port':'The incoming-mail server port, interpreted with the configured protocol and TLS mode.',
'in_certificate':'The incoming connection’s certificate/security option; the supported codes below determine the selected transport setting.',
'out_kind':'The configured outgoing-mail transport type, such as SMTP.',
'out_host':'The outgoing-mail server hostname.',
'out_port':'The outgoing-mail server port.',
'out_secure':'The configured outgoing-mail transport security mode; it is distinct from storing the mailbox credential encrypted at rest.'})
define('plateforme.BackgroundJob',{
'payload':'The JSON arguments for the allow-listed task_kind handler. The worker dispatch table controls what runs; the payload is not unrestricted executable code.',
'result':'The handler’s stored structured result, used by the requester to inspect completed work.',
'history':'The sequence of worker-attempt/transition details retained for retries and supervision.',
})
define('plateforme.Backup',{'rows':'The archive’s table/model row-count summary, used to describe/check the backup contents; these are not live application records in this field.'})
define('plateforme.MaintenanceRun',{'items':'The structured summary/count of items handled by this maintenance run, with the exact shape determined by the maintenance kind.'})
define('plateforme.InstalledModule',{'manifest':'The installed module-package metadata (dependencies, features, functions and package identity where supplied). It describes the package; executable behavior remains in reviewed application code.'})
define('sync.OnlineBookingJob',{'result':'The structured result returned by the agency booking relay, such as the created ticket/reference or rejection details. DONE does not by itself prove external payment settlement.'})
define('sessions.Session',{'session_key':'The framework’s unique session identifier used by the browser cookie to reference server-side state. It is a credential and must not be published.',
'session_data':'Django’s encoded/signed serialized session state. It is not a readable JSON preference field and must be handled by the configured session backend.',
'expire_date':'The framework session’s expiry timestamp, used to reject/prune expired server-side sessions.'})
define('ticketing.Customer',{'points':'The customer’s current loyalty-point balance, updated through point-movement workflows.'})
define('ticketing.LoyaltyMove',{'points':'The signed loyalty-point change for this event; positive and negative adjustments affect the customer’s balance in opposite directions.'})
define('ticketing.Ticket',{'points':'The loyalty-point quantity attributed to this ticket, used when earning or reversing points on cancellation.'})
define('treasury.Denomination',{'value':'The monetary face value of one unit of this bill/coin; counted quantities are multiplied by this amount.'})
define('treasury.RefundPolicy',{'category':'Whether this configured refund rule applies to baggage or parcels.',
'value':'The deduction input interpreted as a percentage or fixed monetary amount according to kind.'})
define('treasury.Operation',{'source':'The producing workflow category (manual, road fee, refund, cash gap, session transfer, payroll, commerce or reversal), used to trace and classify shared cash movements.'})
define('treasury.Payment',{'source':'The transport collection category (ticket, baggage, parcel or delivery), which selects the related source record and session aggregation category.'})
define('courier.Parcel',{'content':'The parcel-content declaration recorded at registration, separate from operational notes and the nature category.'})
for model in ['accounting.AccountingSettings']:
 for prefix,subject in [('entry_number','accounting entry'),('batch_number','accounting import batch')]:
  define(model,{prefix+'_format':f'The human-readable {subject} numbering pattern interpreted by accounting formatting. Supported percent placeholders represent the sequence/date; see the numbering service.',prefix+'_size':f'The zero-padded numeric digit width for generated {subject} numbers.'})
define('accounting.Journal',{'number_format':'The journal voucher-number pattern; when absent, the numbering service applies its journal/default fallback.',
'number_size':'The zero-padded numeric digit width for journal voucher numbers.'})
define('business.Numbering',{'format':'The commercial object-number pattern. %n is the sequence number; supported date/branch placeholders are expanded by the numbering service.',
'size':'The zero-padded numeric digit width of this object’s commercial number, not a file-size value.'})
for field,subject in {'archive_request':'price requests','archive_quote':'quotes','archive_order':'orders','archive_delivery':'deliveries','archive_return':'returns','archive_invoice':'invoices','archive_credit_note':'credit notes','archive_settlement':'settlements','archive_operation':'miscellaneous operations'}.items():
 define('business.BizSettings',{field:f'The configured archiving cutoff date for {subject}; archival processing uses it to decide which eligible records leave normal active views.'})
for prefix,subject in [('ticket','ticket'),('baggage','baggage registration'),('parcel','parcel shipment'),('trip','trip'),('customer','loyalty customer'),('session','cash session'),('explanation','cash explanation request')]:
 define('transport.Settings',{prefix+'_format':f'The {subject} numbering pattern. %n is the sequence component; supported date/branch placeholders are resolved by transport numbering.',prefix+'_size':f'The zero-padded sequence digit width used to generate {subject} numbers.'})
for prefix,subject in [('trip','trips'),('ticket','tickets'),('baggage','baggage registrations'),('parcel','parcel shipments')]:
 define('transport.Settings',{'archive_days_'+prefix:f'The configured age in days after which eligible {subject} can be archived when archiving is enabled.'})
for suffix,subject in {'ticket':'ticket revenue','baggage':'baggage revenue','parcel':'parcel/delivery revenue','third_party':'third-party balances','commission':'commission charges','retention':'retained revenue','surplus':'cash surpluses','shortage':'cash shortages'}.items():
 define('transport.Settings',{'gl_'+suffix:f'The ledger account number/prefix proposed for {subject} in transport-to-accounting import mapping. It is a textual mapping, not an Account foreign key.'})

RELATIONS={
'company':COMMON['company'],
'created_by':COMMON['created_by'],
'updated_by':COMMON['updated_by'],
'validated_by':COMMON['validated_by'],
'closed_by':COMMON['closed_by'],
'uploaded_by':COMMON['uploaded_by'],
'branch':'The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access.',
'managers':'The explicitly assigned user managers for this resource. The relevant service combines this list with normal module/action privileges; an empty-list policy depends on that resource.',
'profiles':'The company access profiles assigned to the user; their module/function/privilege memberships contribute to effective permissions.',
'branches':'The additional company branches assigned to the user for branch-scoped access.',
'crew':'The operational crew assigned to the plan/trip. CrewMember is a fleet record, separate from HR employment contracts.',
'extra_deductions':'The additional deduction configurations specifically assigned to this employment contract.',
'allowances':'The earnings included in this named salary base before its ceiling/calculation rules are applied.',
'payslips':'The payroll results covered by this HR payment order. These links support settlement-state updates without recalculating salary.',
 'treasury_operations':'The shared treasury movements produced by this commercial operation/settlement, retained to trace and reverse its financial effects.',
'attachments':'The uploaded attachment records associated with this internal message. A stored relation does not imply every compose/send path implements attachment transmission.',
 'users':'Users explicitly permitted to use this document template. The template selector interprets an empty list as all otherwise-authorized users.',
'parent':'The parent in this record’s hierarchy, used to organize departments/accounts; model-specific rules determine whether it is user-chosen or rebuilt from account-number prefixes.',
 'source':'The preceding commercial document from which this one was converted, preserving lineage and remaining-quantity controls.',
'reversal_of':'The original entry/movement corrected by this inverse operation. Reversal preserves the original history instead of silently rewriting it.',
'contract':'The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts.',
'person':'The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account.',
 'treasury':'The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow.',
'counter_treasury':'The opposite account for a transfer, paired with treasury; its debit/credit effect is applied by the transfer service.',
'pre_backup':'The safety backup associated with this import/update attempt, retained so the pre-operation state can be identified.',
'run':'The simulation run that produced this payslip, including its frozen calculation inputs.',
'period':'The payroll period whose lifecycle controls this run/payslip/declaration.',
'bank':'The configured payout bank account when this HR record uses bank/cheque/transfer treatment.',
'cash':'The configured payout cash account when this HR record uses cash payment.',
'default_branch':'The branch proposed as the user’s principal working agency; access still depends on the account’s allowed branches and permissions.',
'cashier':'The user responsible for the transport cash shift; open-session constraints prevent simultaneous conflicting cashier sessions.',
'site':'The replication site associated with this business branch, linking operational scope with instance synchronization topology.',
'journal':'The accounting journal used by this account/entry/import, including its manager, type and account-prefix controls.',
'opening_journal':'The dedicated accounting journal used for generated brought-forward/opening entries.',
'closing_journal':'The dedicated accounting journal used for generated year-end closing entries.',
'current_year':'The company’s selected accounting exercise used as the default context for entry/report operations.',
'account':'The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions.',
}
RELATION_OVERRIDES={
 'accounting.Account.parent':'The longest existing account-number prefix chosen as the parent by chart-tree rebuilding; the account hierarchy is not an arbitrary manual grouping.',
 'espace.Contact.owner':'The user owning the contact; public/private scope is evaluated with ownership and company visibility.',
 'espace.Task.user':'The user whose personal calendar owns this task/template.',
 'espace.UserPreference.user':'The user whose preference value is stored under key.',
 'messagerie.MailAccount.user':'The user to whom this mailbox account is assigned, distinct from a message sender.',
 'messagerie.InternalMessage.sender':'The application user composing/sending this internal message.',
 'messagerie.InternalRecipient.user':'The recipient user whose read/deletion state this delivery row tracks.',
 'iam.ProfilePrivilege.privilege':'The exact action permission granted to the profile by this membership row.',
 'iam.ProfileFunction.function':'The exact function enabled for the profile by this membership row.',
 'payroll.Payment.treasury_operation':'The shared treasury movement created when this HR payment is validated; invalidation can reverse its financial effect through that movement.',
 'business.Document.advance_operation':'The shared treasury movement produced for the document’s advance, used to prevent losing/duplicating its financial effect.',
 'business.BankStatementLine.operation':'An existing shared treasury operation matched to this imported bank-evidence line; matching does not create the operation.',
 'business.BankStatementLine.payment':'An existing transport collection-register payment matched to this bank-evidence line; this is not a new collection.',
 'courier.ParcelHandover.parcel':'The shipment whose received-piece balance this particular handover reduces.',
 'ticketing.Ticket.return_of':'The outward ticket for this paired return ticket. A return leg may remain open without an assigned trip.',
 'ticketing.Ticket.customer':'The optional loyalty customer matched to this passenger sale; the ticket also preserves its own passenger identity snapshot.',
}
for model,description in {
'core.Notification':'The user to whom this notice is addressed and whose read state it records.',
'core.CompanySettingsVersion':'The user who saved this company-settings revision.',
'core.ExchangeRate':'The user who recorded the dated currency rate, where an actor is available.',
'core.Draft':'The user who owns and can resume this unfinished form.',
'accounting.AccountingSettingsVersion':'The user who saved this accounting-settings revision.',
'business.BizSettingsVersion':'The user who saved this commercial-settings revision.',
'hr.HrSettingsVersion':'The user who saved this HR-settings revision.',
'documents.DocumentTemplateVersion':'The user who saved this historical document-template revision.',
'audit.AuditEvent':'The account that performed the audited action, if still available; username also preserves its recorded display identity.',
'dataio.ImportJob':'The user who submitted/executed this import job.',
'dataio.ExportJob':'The user who requested this export.',
'payroll.PayRun':'The user who initiated this payroll simulation run.',
'espace.Task':'The user whose personal calendar owns this task or reusable template.',
'espace.UserPreference':'The user whose named preference is stored here.',
'messagerie.MailAccount':'The user to whom this mailbox configuration belongs.',
'messagerie.InternalRecipient':'The recipient whose individual read/deletion state this row records.',
'plateforme.ModuleUpdateJob':'The user who initiated this module-update attempt.',
'plateforme.MaintenanceRun':'The user who requested/performed the maintenance operation.',
'sms.SmsTopup':'The user who recorded the SMS-credit top-up.',
'sms.SmsCampaign':'The user who initiated the grouped SMS send.',
'sync.SyncBatch':'The user associated with the supervised synchronization request, if one was recorded.',
'business.StockCount':'The user who recorded the physical stock count.',
'business.StockMove':'The user recorded as producing this stock movement.',
'business.Transformation':'The user who recorded the stock transformation.',
'business.ContractEvent':'The user who recorded this subscription lifecycle decision.',
'business.CashCount':'The user who recorded the denomination count.',
'courier.ParcelEvent':'The user who recorded the shipment tracking event.',
'courier.ParcelHandover':'The user who confirmed the physical parcel handover.',
'ticketing.LoyaltyMove':'The user associated with this points adjustment/redemption, if recorded.',
'ticketing.SeatHold':'The clerk/account temporarily holding this seat while completing a sale.',
'treasury.Payment':'The user who recorded the transport collection event.',
'trips.TripEvent':'The user who recorded this operational trip event.',
'iam.UserSession':'The user authenticated by this application session.',
'iam.PasswordHistory':'The user whose previous password hash is retained.',
'iam.PasswordResetToken':'The user whose activation/password-reset flow this expiring token authorizes.',
'plateforme.PlatformOperatorGrant':'The account explicitly granted instance-local platform authority, separate from tenant profiles.',
}.items():
 RELATION_OVERRIDES[model+'.user']=description
RELATIONS.update({
'checked_by':'The user recorded as performing the departure-compliance check.',
'matched_by':'The user who reconciled this bank-evidence line to an existing financial movement.',
'opened_by':'The user who opened this point-of-sale session.',
'generated_by':'The user who generated the stored declaration output.',
'restored_by':'The user who performed the recorded backup restoration.',
'settled_by':'The user who finalized settlement of this transport cash session.',
})
# More precise meanings where shared timestamp/version wording would be misleading.
define('core.CompanySettings',{'version':'The company-settings revision incremented by its settings-save workflow and used to identify historical CompanySettingsVersion snapshots.'})
define('accounting.AccountingSettings',{'version':'The accounting-settings revision maintained by its settings-save workflow, independent of BaseModel row versioning.'})
define('business.BizSettings',{'version':'The commercial-settings revision maintained by its settings-save workflow and version snapshots.'})
define('sms.SmsMessage',{'is_deleted':'The SMS-history logical-deletion marker. This model does not inherit BaseModel’s filtered manager, so consumers must apply the appropriate visibility filter.'})
define('business.Article',{'period':'The recurrence unit for subscription-capable catalogue items (day/week/month/year), not a payroll YYYY-MM key.'})
define('iam.ModuleCatalog',{'code':'The stable permission/module key (for example ADMIN, BOOKING, BUSINESS, HRPAYROLL or ACCOUNTING). Display brands such as Pilotis or Transvia do not replace this key.'})
define('iam.ProfileModule',{'module_code':'The stable module key enabled for this profile. Function and privilege grants are still required for protected actions.'})
define('transport.Settings',{'version':'The transport-settings revision counter stored by its configuration workflow; this model does not inherit BaseModel’s automatic save-version increment.'})

# Cameroon remediation controls (20 December 2026).
PURPOSES['business']['PosCheckout']='Instance-local durable checkout identity linking an unchanged cashier request to its original document/change without replaying sale effects. Excluded from replication and module restore.'
PURPOSES['dataio']['PortabilityArchive']='Receipt for an encrypted inspection-only portability ZIP. It does not activate or replay the source financial records.'
PURPOSES['hr']['RuleSchedule']='Effective-date overlay selecting an immutable scripted payroll rule version for the actual payroll period start, with reasoned future cancellation.'
PURPOSES['iam']['MfaDevice']='Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.'
PURPOSES['sync']['RejectedStockAttempt']='Preserved fingerprint of a specific stock attempt explicitly rejected after authorized reconciliation, allowing safe retry of the rest of its batch.'
PURPOSES['sync']['SyncPeer']='Revocable company/branch/node replication credential with explicit model read/write grants and a token digest.'
PURPOSES['treasury']['MobileMoneyAccount']='Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.'
PURPOSES['treasury']['MobileMoneyIntent']='Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.'
define('accounting.Entry',{'correction_reason':'Required explanation retained on the inverse/replacement pair correcting a posted original; it does not authorize editing the original.'})
define('business.PosCheckout',{
'request_key':'Stable browser request reference retained across retries; unique within its company.',
'request_hash':'SHA-256 of the actor, desk, customer, normalized cart and payment/delivery details; changed input cannot reuse the reference.',
'document':'The original completed sales invoice. A pending row is not committed independently of its sale transaction.',
'change':'The original cash change returned to the cashier, retained so a retry returns the same result.'})
define('dataio.PortabilityArchive',{
'checksum':'SHA-256 of the original ZIP bytes, used to deduplicate inspection uploads within a company; not proof of authorship.',
'artifact_path':'Private server path of the encrypted inspection archive under the company backup directory; never a public media URL.',
'size_bytes':'Stored encrypted artifact size counted toward the administrative storage quota.',
'manifest':'Non-content summary of source identity, modules, counts, date and continuation cursor shown in inspection receipts.'})
define('hr.RuleSchedule',{
'version':'Immutable RuleVersion holding the exact source and parameters selected by this effective-date overlay.',
'supersedes':'Earlier open-ended schedule closed by this successor. Cancelling the latest future successor reopens that predecessor.',
'effective_from':'First eligible payroll period start date, future-only when scheduling; not the current calculation date.',
'effective_until':'Last eligible payroll period start date, inclusive; empty means open-ended.',
'active':'Whether the selected version is enabled during this window; an inactive overlay deliberately disables it.',
'status':'SCHEDULED participates in selection; CANCELLED retains evidence without selecting the version.',
'reason':'Required explanation for scheduling the future rule version.',
'cancellation_reason':'Required explanation retained when an eligible future schedule is cancelled.'})
define('iam.MfaDevice',{
'secret_enc':'Encrypted authenticator seed used by the established TOTP verifier; never expose it in exports, logs or model documentation values.',
'enabled_at':'Time enrollment was completed with a valid authenticator proof.',
'last_counter':'Highest accepted TOTP time counter, advanced atomically to prevent reuse of the same proof.',
'recovery_hashes':'One-way digests of unused single-use recovery codes, consumed atomically; plaintext codes are shown only at generation.',
'generation':'Assurance revision used to invalidate earlier verified sessions after authenticator reset or replacement.'})
define('sync.SyncConflict',{
'fingerprint':'Stable digest of the quarantined stock attempt identity/content used to avoid duplicate conflict evidence.',
'resolved_at':'Time an authorized reviewer recorded the explicit reconciliation decision.',
'resolution_reason':'Reviewer explanation and supporting reconciliation references retained with the decision.'})
define('sync.RejectedStockAttempt',{'fingerprint':'Digest identity of the exact rejected stock attempt; its presence skips only that attempt on retry, not unrelated batch records.'})
define('sync.SyncPeer',{
'node_id':'Explicit branch-node identity tied to this peer, independent of the bearer token.',
'token_digest':'One-way digest of the randomly provisioned peer credential; plaintext tokens are not stored here.',
'read_entities':'Explicit allowlist of model labels this peer may receive, still subject to company/branch/FK/direction checks.',
'write_entities':'Explicit allowlist of upstream model labels this peer may propose; it does not override master-owned restrictions.',
'expires_at':'Time after which the server refuses the peer credential.',
'revoked_at':'Recorded revocation time; a revoked credential cannot authenticate.'})
define('treasury.MobileMoneyAccount',{
'enabled':'Explicit switch allowing real provider submissions for this merchant configuration.',
'base_url':'Approved fixed HTTPS provider endpoint; arbitrary hosts and redirects are refused.',
'provider':'Provider adapter identity; currently the implemented MTN lifecycle, not an arbitrary payment-mode label.',
'target':'Provider target environment; live Cameroon XAF must not be confused with sandbox currency behavior.',
'credentials_enc':'Encrypted per-product merchant credentials; never echo these values in forms or exports.'})
define('treasury.MobileMoneyIntent',{
'provider_reference':'Stable UUID supplied to the provider and reused on uncertain or duplicate submission.',
'request_key':'Company-unique local request reference retained across browser retries.',
'request_hash':'Digest binding the local reference to the actor/account/amount/payer request; rejects changed-input reuse.',
'payer_enc':'Encrypted payer telephone number needed for verified provider matching; excluded from portability bundles.',
'payer_hint':'Last four telephone digits displayed to identify the payer without exposing the full number.',
'state':'Internal verified lifecycle state; PENDING or REVIEW is not proof of payment.',
'provider_status':'Last observed provider status, checked with amount/currency/reference/payer identity before creating money effects.',
'financial_id':'Provider transaction identity, unique when populated within the merchant account.',
'operation':'Single linked treasury receipt or expense created only after provider confirmation.',
'refund_of':'Original collection for a full refund; one linked refund intent is allowed, original evidence remains.',
'submitted_at':'Time the durable intent was submitted or marked for provider processing.',
'next_check_at':'Next eligible reconciliation poll time; callbacks can request an earlier poll but do not confirm money.',
'last_error':'Bounded diagnostic code for uncertain submission, unverified status, identity mismatch or local posting failure; no raw provider secret/body.',
'lease_token':'Fencing UUID identifying the worker that currently owns provider processing.',
'lease_until':'Expiry of the temporary processing lease, allowing controlled retry after worker interruption.'})
