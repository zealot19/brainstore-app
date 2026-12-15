# hr.Transfer

A dated branch/department reassignment with application state and previous assignment snapshot.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_transfer`.
- Source: [Declaration](../../../../apps/hr/models.py#L759).
- Default ordering: `["-transfer_date"]`.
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
| [contract](contract.md) | `ForeignKey` | The employment/subscription contract governing this record; the relationship target below distinguishes HR contracts from commercial document contracts. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [transfer_date](transfer_date.md) | `DateField` | The date from which the employee branch/department reassignment is intended to apply. |
| [schedule](schedule.md) | `ForeignKey` | Links this hr.Transfer record to its associated work schedule (hr.WorkSchedule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [department](department.md) | `ForeignKey` | Links this hr.Transfer record to its associated department (hr.Department). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [comments](comments.md) | `TextField` | Free-text context supporting the decision or entry. It does not replace structured status, amount or date fields. |
| [previous_values](previous_values.md) | `JSONField` | The contract-field snapshot captured immediately before applying this dated HR decision. Invalidation uses it to restore the prior assignment/compensation where allowed. |
| [applied_on_contract](applied_on_contract.md) | `BooleanField` | Records whether the dated HR decision has actually changed the employment contract, distinct from merely saving/approving the decision record. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)
