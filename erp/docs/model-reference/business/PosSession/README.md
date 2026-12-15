# business.PosSession

A point-of-sale cash-desk day/shift and its sales/cash/credit totals.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_possession`.
- Source: [Declaration](../../../../apps/business/models.py#L707).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [treasury](treasury.md) | `ForeignKey` | The shared cash/bank/Mobile Money account used by this operation or payout. Its account kind, branch, managers and allowed uses are checked by the workflow. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [opened_by](opened_by.md) | `ForeignKey` | The user who opened this point-of-sale session. |
| [closed_by](closed_by.md) | `ForeignKey` | The user recorded as closing this period/session. |
| [closed_at](closed_at.md) | `DateTimeField` | When this period/session was closed by its workflow. |
| [sales_count](sales_count.md) | `PositiveIntegerField` | The number of sales summarized for this point-of-sale session. |
| [sales_total](sales_total.md) | `BigIntegerField` | The total value of sales summarized for this point-of-sale session. |
| [cash_total](cash_total.md) | `BigIntegerField` | The cash-paid portion summarized for the point-of-sale session. |
| [credit_total](credit_total.md) | `BigIntegerField` | The on-credit portion summarized for the point-of-sale session. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["treasury", "date"]]`.


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.Document.pos_session](../Document/pos_session.md)
- [business.Settlement.pos_session](../Settlement/pos_session.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
