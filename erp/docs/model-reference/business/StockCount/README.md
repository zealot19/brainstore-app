# business.StockCount

A physical count snapshot used to reconcile theoretical and counted stock.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_stockcount`.
- Source: [Declaration](../../../../apps/business/models.py#L392).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [warehouse](warehouse.md) | `ForeignKey` | Links this business.StockCount record to its associated warehouse (business.Warehouse). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [lines](lines.md) | `JSONField` | The stored physical-count rows and their quantities/lot context used to compare counted stock with theoretical stock. Review the count service before editing its JSON shape. |
| [user](user.md) | `ForeignKey` | The user who recorded the physical stock count. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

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
