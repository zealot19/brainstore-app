# business.Transformation

A stock conversion consuming one article quantity and producing another.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_transformation`.
- Source: [Declaration](../../../../apps/business/models.py#L403).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [reference](reference.md) | `CharField` | The source voucher, receipt or external reference used to reconcile this record with supporting evidence. |
| [date](date.md) | `DateField` | The business/accounting date assigned to this operation; it can differ from the technical creation timestamp. |
| [warehouse](warehouse.md) | `ForeignKey` | Links this business.Transformation record to its associated warehouse (business.Warehouse). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [from_article](from_article.md) | `ForeignKey` | Links this business.Transformation record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [from_qty](from_qty.md) | `DecimalField` | The quantity of the input article consumed by a stock transformation. |
| [to_article](to_article.md) | `ForeignKey` | Links this business.Transformation record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [to_qty](to_qty.md) | `DecimalField` | The quantity of the output article produced by a stock transformation. |
| [user](user.md) | `ForeignKey` | The user who recorded the stock transformation. |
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
