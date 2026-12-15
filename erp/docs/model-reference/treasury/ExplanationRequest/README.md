# treasury.ExplanationRequest

A formal request to explain a cash discrepancy, with due time and response state.

[Shared treasury (Transvia, Talencia and Mercantis)](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `treasury_explanationrequest`.
- Source: [Declaration](../../../../apps/treasury/models.py#L113).
- Default ordering: `["-requested_on", "-created_at"]`.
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
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [session](session.md) | `ForeignKey` | Links this treasury.ExplanationRequest record to its associated cash session (treasury.CashSession). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [requested_on](requested_on.md) | `DateField` | The business date on which the cash explanation was requested. |
| [due_hours](due_hours.md) | `PositiveSmallIntegerField` | The permitted response delay in hours for a cash-explanation request. |
| [subject](subject.md) | `CharField` | The short subject/heading of the message or explanation request. |
| [body](body.md) | `TextField` | The stored message/notice content delivered or displayed by the owning communication workflow. |
| [answer](answer.md) | `TextField` | The cashier/addressee’s response to an explanation request, retained with its response state. |
| [answered_on](answered_on.md) | `DateTimeField` | When an explanation response was submitted. |
| [addressed_to](addressed_to.md) | `ForeignKey` | Links this treasury.ExplanationRequest record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/treasury/models.py#L134).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
