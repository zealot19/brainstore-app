# treasury.CashSession

A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

[Shared treasury (Transvia, Talencia and Mercantis)](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `treasury_cashsession`.
- Source: [Declaration](../../../../apps/treasury/models.py#L68).
- Default ordering: `["-opened_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [title](title.md) | `CharField` | A short title used to identify this task/message/training/shift. Person/account civility fields use the model-specific explanation below. |
| [scheduled_start](scheduled_start.md) | `DateTimeField` | The expected start timestamp of a planned transport cash session. |
| [scheduled_end](scheduled_end.md) | `DateTimeField` | The expected end timestamp of a planned transport cash session. |
| [count_snapshot](count_snapshot.md) | `JSONField` | The denomination/other-value catalogue frozen at counting time, used to interpret count_lines even if counting references change later. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [cashier](cashier.md) | `ForeignKey` | The user responsible for the transport cash shift; open-session constraints prevent simultaneous conflicting cashier sessions. |
| [opened_at](opened_at.md) | `DateTimeField` | When the cash shift/account session was opened. |
| [opening_float](opening_float.md) | `BigIntegerField` | The cash float recorded at the start of the transport cashier session. |
| [closed_at](closed_at.md) | `DateTimeField` | When this period/session was closed by its workflow. |
| [settled_at](settled_at.md) | `DateTimeField` | When the transport cash session was finally settled after closing/count controls. |
| [settled_by](settled_by.md) | `ForeignKey` | The user who finalized settlement of this transport cash session. |
| [total_tickets](total_tickets.md) | `BigIntegerField` | The session’s recorded ticket-collection total, derived from collection events rather than simply counting paid-ticket rows. |
| [total_baggage](total_baggage.md) | `BigIntegerField` | The session’s recorded baggage-collection total. |
| [total_parcels](total_parcels.md) | `BigIntegerField` | The session’s recorded parcel/delivery collection total according to the session calculation. |
| [total_expenses](total_expenses.md) | `BigIntegerField` | The session’s recorded validated expense total. |
| [total_receipts](total_receipts.md) | `BigIntegerField` | The session’s recorded additional receipt total. |
| [total_non_cash](total_non_cash.md) | `BigIntegerField` | The session’s recorded non-cash collection total, separated from cash counted at closing. |
| [theoretical_balance](theoretical_balance.md) | `BigIntegerField` | The expected cash balance computed from opening float and eligible session cash movements. |
| [counted_balance](counted_balance.md) | `BigIntegerField` | The actual cash amount declared by the session’s denomination/other-value count. |
| [gap](gap.md) | `BigIntegerField` | The difference between counted and expected cash. The owning counting service defines its sign and any approved adjustment operation. |
| [count_lines](count_lines.md) | `JSONField` | A mapping from denomination/other-value code to the counted integer quantity/value accepted by the counting service; the frozen count_snapshot supplies its interpretation. |
| [surplus_tolerance](surplus_tolerance.md) | `BigIntegerField` | The allowed positive cash discrepancy before the configured explanation/control policy is triggered. |
| [shortage_tolerance](shortage_tolerance.md) | `BigIntegerField` | The allowed cash shortage before the configured explanation/control policy is triggered. |
| [transfer_to](transfer_to.md) | `ForeignKey` | Links this treasury.CashSession record to its associated treasury (treasury.Treasury). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [observation](observation.md) | `TextField` | A free-text operational observation preserved with the transaction. |
| [reopen_count](reopen_count.md) | `PositiveSmallIntegerField` | How often the transport cash session has been reopened; retained for control and traceability. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_open_session_desk

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_open_session_desk",
  "fields": [
    "treasury"
  ],
  "definition": {
    "name": "uniq_open_session_desk",
    "fields": [
      "treasury"
    ],
    "condition": "(AND: ('status', 'OPEN'))"
  }
}
```

### uniq_open_session_cashier

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_open_session_cashier",
  "fields": [
    "cashier"
  ],
  "definition": {
    "name": "uniq_open_session_cashier",
    "fields": [
      "cashier"
    ],
    "condition": "(AND: ('status', 'OPEN'))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/treasury/models.py#L109).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [treasury.ExplanationRequest.session](../ExplanationRequest/session.md)
- [treasury.Operation.session](../Operation/session.md)
- [treasury.Payment.session](../Payment/session.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
