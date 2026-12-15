# How communication between modules works

This is the final chapter of the [model and field reference](README.md). It describes the current code, including the difference between modules in one installation and replication between separate installations. Field names below link to their individual reference pages.

## 1. Modules share one Django application and database per instance

Pilotis, Transvia, Mercantis, Talencia and Equilibra are business modules inside the same Django project. Their Python applications are registered together in [INSTALLED_APPS](../../config/settings/base.py#L34). Within one instance, a payroll or commercial service normally calls another Python service directly and reads/writes shared Django models. It does not need an HTTP request to the treasury or accounting module merely because the user changed business modules.

The important shared identities are [Company](core/Company/README.md), [Branch](core/Branch/README.md) and [User](iam/User/README.md). A foreign key stores the target identifier; the ORM follows it to the same record. A many-to-many field stores membership rows in an intermediate table. A generic pair such as `source_type` + `source_id`, or `object_type` + `object_id`, is resolved by application code and is not protected as one database foreign key.

```mermaid
flowchart TD
    Core["Pilotis: company, branch, user and access"]
    Transport["Transvia: trips, tickets, baggage and parcels"]
    HR["Talencia: employees, payroll and disbursements"]
    Commerce["Mercantis: documents, stock and settlements"]
    Treasury["Shared Treasury: accounts, collection register and movements"]
    Accounting["Equilibra: import batches, entries and reports"]
    Documents["Shared document layouts and print settings"]
    Audit["Shared audit service; local audit journal"]
    Core --> Transport
    Core --> HR
    Core --> Commerce
    Core --> Accounting
    Transport -->|"record_payment / refund"| Treasury
    HR -->|"validate_payment"| Treasury
    Commerce -->|"post / reverse movements"| Treasury
    Transport -->|"producer data selected for import"| Accounting
    HR -->|"payroll / payments selected for import"| Accounting
    Commerce -->|"invoices, settlements and stock selected for import"| Accounting
    Transport --> Documents
    HR --> Documents
    Commerce --> Documents
    Accounting --> Documents
    Treasury --> Audit
    Accounting --> Audit
```

The machine-readable [relationship list](relationships.json) records every declared FK/one-to-one/many-to-many link. Model indexes also list incoming relationships. A relationship edge shows a data dependency; it does not mean saving either row automatically executes a transaction in the other module.

## 2. Access and company scope are checked across those calls

A request establishes the user/company/branch context. Access is calculated from active profiles and their module, function and privilege grants. The module must still be installed; a module marked read-only retains only read permissions. Resource manager lists and branch restrictions supply additional checks in the relevant workflow. Platform-operator authority is a separate local grant, not just a synchronized user field. See [privilege calculation](../../apps/iam/services/privileges.py#L45), [BaseModel context handling](../../apps/core/models_base.py#L42) and [operator-grant credential binding](../../apps/plateforme/models.py#L193).

For example, `payroll.Payment.treasury_account` and `business.Settlement.treasury` both point to [treasury.Treasury](treasury/Treasury/README.md). They are not copies of an HR bank and a commerce bank. By contrast, [fleet.Partner](fleet/Partner/README.md), [hr.Partner](hr/Partner/README.md) and [business.Partner](business/Partner/README.md) are three different business records. Matching names do not automatically merge or synchronize them. A [fleet.CrewMember](fleet/CrewMember/README.md) is also separate from an [hr.Person](hr/Person/README.md).

The company foreign key supplies ownership, but it does not automatically validate every linked record’s tenant or every permission. Application services must perform those checks. Database constraints, model `clean()`, forms and service authorization are different enforcement layers; direct writes to a status field skip the workflow that gives that state its meaning.

## 3. Transvia records collections in the shared treasury

A successful [ticket sale](../../apps/ticketing/services.py#L102) checks the trip/seat/fare and asks the treasury service for the required account/open cashier session. The collection is recorded through [record_payment](../../apps/treasury/services.py#L78) as a [treasury.Payment](treasury/Payment/README.md), pointing to the ticket and the session that actually collected that portion.

A reservation can have an unpaid balance. When the balance is collected later, [pay_balance](../../apps/ticketing/services.py#L213) writes another collection for the later session. This is why the cash session sums collections rather than simply adding the prices of tickets currently marked paid. Baggage registration and parcel registration/delivery use the same collection service, with their own source categories and related records. See [baggage registration](../../apps/courier/services.py#L20) and [parcel handover](../../apps/courier/services.py#L193).

Refunds and other cash adjustments use shared [treasury.Operation](treasury/Operation/README.md) movements and their source/reversal lineage. A ticket/parcel status, a collected amount and an accounting ledger entry represent different facts.

## 4. Talencia disburses payroll through that same treasury

The payroll engine first reads HR contracts, configured earnings/deductions, time/event data and monthly assignments to produce a [PayRun](payroll/PayRun/README.md) and [Payslip](payroll/Payslip/README.md) records. The run and slips preserve calculation/configuration snapshots. Simulated, validated, closed and settled are distinct states.

[generate_from_payroll](../../apps/payroll/services.py#L319) prepares HR payment orders for eligible approved payroll. It does not itself mean money has left the account. [validate_payment](../../apps/payroll/services.py#L393) then:

1. Locks/rechecks the payment and linked payslips.
2. Checks their amount, payroll/settlement state, account and payment method.
3. Applies the configured approval/payment separation (the implementation has a superuser exception).
4. Checks the shared account balance and minimum balance.
5. Calls `treasury.services.make_operation` to create an expense with group/source `PAYROLL`.
6. Stores the resulting movement in [treasury_operation](payroll/Payment/treasury_operation.md) and updates the slips’ settlement state.

[Invalidating the payment](../../apps/payroll/services.py#L426) reverses/invalidates the linked treasury effect and returns the order/slips to their appropriate unsettled states. It does not rerun the salary calculation just to restore a bank balance.

Loan approval also has a financial workflow: [approve_loan](../../apps/payroll/services.py#L226) handles approval/disbursement and scheduled recovery; loan repayments are associated with payroll installments. The model’s `amount`, `advance` (already repaid at the start), `repaid_amount` and calculated `remaining` are separate values.

## 5. Mercantis separates stock, invoices and money

Commercial documents form a chain through [Document.source](business/Document/source.md) and [DocumentLine.source_line](business/DocumentLine/source_line.md). Conversion keeps the origin and remaining quantities. Physical goods flow through stock-lot/movement services; payment flow uses settlements and shared treasury movements. These are coordinated by the document/payment services, not by the existence of a foreign key alone.

- [Document saving and advance handling](../../apps/business/documents.py#L222) can post a linked shared-treasury advance and applies the document type’s stock rules.
- [Delivery validation](../../apps/business/documents.py#L557) and [return handling](../../apps/business/documents.py#L607) call the stock layer to create/reverse movement records. Direct invoices can also have stock behavior under [_stock_for_invoice](../../apps/business/documents.py#L239); a separate delivery is not universally required.
- [create_settlement](../../apps/business/payments.py#L119) creates a settlement, allocates it through [Allocation](business/Allocation/README.md), posts eligible cash movements and refreshes document paid amounts.
- The payment layer calls [_post](../../apps/business/payments.py#L46), which delegates to `treasury.make_operation` with source/group `BUSINESS`. Its [treasury_operations](business/Settlement/treasury_operations.md) membership retains those movement links.
- Cheques in portfolio/remitted states have a different lifecycle from immediately cashed modes. [cash](../../apps/business/payments.py#L209) performs the cashing-stage posting; [cancel_settlement](../../apps/business/payments.py#L222) reverses the eligible financial effect and refreshes affected invoice balances.
- Allocating an existing deposit or offsetting a credit note can reduce invoice balances without a second cash collection.
- [Bank statement matching](business/BankStatementLine/README.md) links imported evidence to an existing movement; the imported statement itself does not create money movements.

The authoritative live treasury balance is calculated by [treasury.balance](../../apps/treasury/services.py#L30), using opening balance, eligible collections and validated receipts/expenses/transfers. It does not add every document marked paid, and it excludes reversal rows according to that calculation.

For illustration only, if an account starts at 0 XAF, a 10,000 XAF transport cash collection, a validated 3,000 XAF payroll expense and a 5,000 XAF commercial cash receipt give 12,000 XAF under the applicable balance rules. The three modules see the same underlying account. Recording an invoice without its cash movement is not an additional 5,000 XAF receipt.

## 6. Equilibra imports producer data as a separate controlled step

A producer transaction does not universally create a validated general-ledger entry immediately. The accounting integration reads selected source data and constructs a batch. [build](../../apps/accounting/imports.py#L470) dispatches to adapters for transport collections/expenses, HR payroll/payments, and commercial invoices/settlements/stock/miscellaneous operations.

The import pipeline is:

```mermaid
sequenceDiagram
    participant User as Authorized accountant
    participant Import as Accounting import service
    participant Producer as Producer models
    participant Map as Account mappings and journals
    participant Ledger as ImportBatch / Entry / EntryLine
    User->>Import: Preview(module, kind, dates, branch)
    Import->>Producer: Read eligible source records
    Import->>Map: Resolve account numbers/prefixes
    Import-->>User: Entries, missing mappings and warnings
    User->>Import: Run approved import
    Import->>Ledger: Create batch and draft entries
    opt Automatic or later validation
        Import->>Ledger: Validate each eligible entry
    end
    Ledger-->>User: Validated or partial batch report
```

[preview](../../apps/accounting/imports.py#L503) checks the period, duplicate/overlapping selection, account mappings and whether any eligible data exists. [run](../../apps/accounting/imports.py#L517) creates [ImportBatch](accounting/ImportBatch/README.md), [Entry](accounting/Entry/README.md) and [EntryLine](accounting/EntryLine/README.md). `source_hash`, `source_ref`, `batch` and the stored report preserve the lineage. Account mappings can come from [ImportSource](accounting/ImportSource/README.md) and producer configuration such as treasury `gl_account`, article accounts or payroll item mappings.

The stored source module codes remain `G_BOOKING`, `G_HR` and `G_BUSINESS`; they map to the current display brands. Renaming a module in the UI does not rename these integration identifiers.

When `auto_validate_imports` is enabled, the service invokes batch validation. [validate_batch](../../apps/accounting/services.py#L661) can leave a batch PARTIAL if some entries fail journal/account/date/evidence checks. That does not mean the original payroll payment or sale failed. Resolve the accounting error and retry the appropriate validation; do not pay employees or collect customers again to repair a ledger import. Ledger reports use their own approved-entry/date rules, so a month-end-dated import can be absent from an earlier weekly cutoff.

## 7. Documents and audit are shared service contracts

Each producer supplies a rendering context for its document type. [render_layout](../../apps/documents/layouts.py#L80) obtains the appropriate layout, checks company/module/type, merges the supplied properties with company/branch/user context, and renders the HTML. [resolve](../../apps/documents/services.py#L182) selects an active template visible to the user, preferring a matching branch over a company-wide fallback. [DocumentTemplate.source](documents/DocumentTemplate/source.md) and [PrintSettings](documents/PrintSettings/README.md) control layout/appearance, not the underlying financial amounts or workflow states. A property available for one document type is not automatically available for every type.

Business services call [audit.emit](../../apps/audit/services.py#L63) with their module/action/verb and optional object, parameters, outcome and diff. The audit service uses the configured triggers/security rules to append an [AuditEvent](audit/AuditEvent/README.md). Audit history is instance-local in the replication membership rules; it is not the same data stream as the synchronization outbox.

CSV/XLSX data import is another shared service: [ImportRoutine](dataio/ImportRoutine/README.md) and its field mappings tell the importer how to resolve approved tables/columns and natural keys. A routine is not an arbitrary cross-module API or permission bypass, and a CSV export is not a restorable module backup.

## 8. External notifications and background work cross a different boundary

For eligible transport events, [queue_event](../../apps/sms/services.py#L58) creates an `SmsMessage` from the active template. It registers dispatch with `transaction.on_commit`, so a rolled-back sale does not deliberately send that queued event before commit. The [SMS provider call](../../apps/sms/services.py#L137) makes an external HTTP JSON request with `to`, `from`, `text` and a Bearer credential. Queueing, provider acceptance and recipient receipt are distinct outcomes. An external failure after database commit is not a rollback of the already committed sale.

External email uses the configured mail accounts and incoming/outgoing mail protocols; internal messages use application recipient rows. Those are separate transports. A payroll or ticket operation does not become an email merely because the user has an email address.

The [background-job service](../../apps/plateforme/services/jobs.py) stores jobs, claims leases, dispatches supported handlers, and records attempts/results. The current `task_kind` choices expose `BACKUP`. This is an explicit durable job mechanism, not a universal event bus automatically running every cross-module operation. Its metadata currently makes UUID-based background-job rows replication-eligible under the general membership rule; do not assume all worker state is excluded merely because it is infrastructure.

## 9. Communication between separate agency/central installations

Replication is optional and separate from the direct local service calls above. When enabled, [capture](../../apps/sync/capture.py#L105) listens to model-save/delete and many-to-many signals and writes a local [ChangeLog](sync/ChangeLog/README.md). It serializes full-row snapshots with FK identifiers. Bulk `QuerySet.update()` bypasses those signals; callers that need replication must explicitly record changes. Applying incoming changes suspends capture to avoid an echo loop.

Actual participation is determined by [membership.py](../../apps/sync/membership.py): framework/sync/local infrastructure exclusions and UUID primary-key requirements. It is not simply “every model listed in the direction registry.” New eligible UUID business models participate by default. Membership rows have a dedicated path identified by their endpoint pair instead of relying on local integer through-table IDs.

[registrations.py](../../apps/sync/registrations.py) declares master-owned configuration and selected agency-origin records. The [agency write guard](../../apps/sync/guard.py) uses DOWN registrations to prevent ordinary local edits, with explicit exceptions for user/mail tracking. The current transport/apply implementation must be read separately from those declarations: the endpoints accept replication-eligible changes and the apply engine compares timestamps. The registry’s configured conflict label is not a guarantee that every conflict is resolved by a separate master-wins branch.

```mermaid
sequenceDiagram
    participant Agency as Agency Django/database
    participant Outbox as Local ChangeLog
    participant HTTP as Central sync HTTP endpoints
    participant Central as Central database / ChangeLog
    participant Peer as Other agency
    Agency->>Outbox: Save/delete/M2M capture
    Agency->>HTTP: POST sync/push (changes)
    HTTP->>Central: Apply eligible rows; re-log for fan-out
    HTTP-->>Agency: Batch received/applied/failed counts
    Agency->>HTTP: GET sync/pull?since=cursor
    HTTP-->>Agency: Changes and next cursor
    Agency->>Agency: Apply with capture suspended
    Peer->>HTTP: Pull later changes
    HTTP-->>Peer: Relayed changes excluding its own origin
```

The [HTTP client](../../apps/sync/client.py) sends JSON, `Authorization: Bearer …` and `X-Schema-Version`. [peer_view](../../apps/sync/views.py#L28) rejects an invalid peer token or schema fingerprint mismatch. [push/pull](../../apps/sync/services.py#L151) use bounded batches and a [SyncCursor](sync/SyncCursor/README.md); failed batches/cursor application are retried according to the service rules. The central node re-logs successfully applied agency changes so other agencies can pull them. This is eventual replication, not a distributed atomic transaction across every office.

[apply_change](../../apps/sync/apply.py#L123) upserts by identity, preserves incoming timestamps, and skips an incoming version older than the local `updated_at`. For eligible logical-deletion models, deletion can become an `is_deleted` marker. Nullable links to non-replicated targets can be cleared. This data-copy path does not replay every original business service: receiving a paid record must not mean calling the sale/payment service again and charging a second time.

Important current boundaries:

- `sync.ChangeLog.version` is a **timestamp** used for comparison; `BaseModel.version` is an **integer** incremented by normal saves.
- The shown peer API authenticates a trusted deployment peer with a shared token and schema parity. Its handlers are not ordinary per-user, company-filtered business REST endpoints; deploying peers requires an appropriately trusted topology.
- Local sessions, password-reset tokens/history, number sequences, audit events, backup archives and mailbox caches have explicit membership exclusions. A model index shows its current eligibility metadata.
- Media capture embeds supported files up to 3 MiB; a stored path for a larger file is not proof that its bytes were transferred by this channel.
- Network interruption can leave an agency temporarily behind. A successful local transaction does not imply every other instance already has it.

Online booking adds a separate relay: [OnlineBookingJob](sync/OnlineBookingJob/README.md) contains a remote trip UUID and request details. The central job polling/result endpoints route it to an agency and record the result/expiry. A job result, row replication and actual payment settlement are three distinct facts.

## 10. A practical way to trace an unexpected result

Start with the original business record and its field page. Follow its actual FK/membership links to the payment, collection or stock movement. For accounting, inspect the import batch and rejected entries separately. For remote visibility, inspect the eligible row’s change outbox, batch/cursor and conflict evidence. For a printed document, inspect the selected template and its supplied context. For an SMS, inspect its queue/provider state.

The source links and field indexes let you follow that chain without assuming that similarly named models, “paid” labels, printed receipts, ledger validation and remote replication all represent the same operation.
