# business.BankStatement

Imported bank evidence for reconciliation; importing does not itself create financial movements.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_bankstatement`.
- Source: [Declaration](../../../../apps/business/models.py#L725).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [opening_balance](opening_balance.md) | `BigIntegerField` | The initial balance used before subsequent recorded movements. Do not enter the same opening value again as a duplicate movement. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.BankStatementLine.statement](../BankStatementLine/statement.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
