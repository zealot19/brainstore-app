# business.CashCount

A recorded denomination count, expected balance and discrepancy for a treasury account.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_cashcount`.
- Source: [Declaration](../../../../apps/business/models.py#L687).
- Default ordering: `["-counted_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [counted_at](counted_at.md) | `DateTimeField` | When a physical cash count was performed/recorded. |
| [user](user.md) | `ForeignKey` | The user who recorded the denomination count. |
| [counts](counts.md) | `JSONField` | The denomination-code to count mapping entered for this physical cash count; counted_total is calculated from these quantities. |
| [counted_total](counted_total.md) | `BigIntegerField` | The physical amount computed from the denomination quantities entered in this count. |
| [book_balance](book_balance.md) | `BigIntegerField` | The account’s expected ledger balance captured for comparison at counting time. |
| [gap](gap.md) | `BigIntegerField` | The difference between counted and expected cash. The owning counting service defines its sign and any approved adjustment operation. |
| [comment](comment.md) | `CharField` | A free-text explanation accompanying this operation or configuration. |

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
