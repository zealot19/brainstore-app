# business.Operation

A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_operation`.
- Source: [Declaration](../../../../apps/business/models.py#L654).
- Default ordering: `["-date", "-created_at"]`.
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
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [counter_treasury](counter_treasury.md) | `ForeignKey` | The opposite account for a transfer, paired with treasury; its debit/credit effect is applied by the transfer service. |
| [nature](nature.md) | `ForeignKey` | Links this business.Operation record to its associated operation nature (business.OperationNature). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [partner](partner.md) | `ForeignKey` | Links this business.Operation record to its associated partner (business.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [side](side.md) | `CharField` | The debit/credit or movement direction selected by the owning accounting/commercial workflow. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [amount](amount.md) | `BigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [vat_rate](vat_rate.md) | `DecimalField` | The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [detail](detail.md) | `TextField` | The longer transaction narrative accompanying its short accounting/treasury label. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [invalidate_reason](invalidate_reason.md) | `CharField` | The explanation required when undoing validation of this commercial operation. |
| [treasury_operations](treasury_operations.md) | `ManyToManyField` | The shared treasury movements produced by this commercial operation/settlement, retained to trace and reverse its financial effects. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/business/models.py#L683).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.Operation_treasury_operations.from_operation](../Operation_treasury_operations/from_operation.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
