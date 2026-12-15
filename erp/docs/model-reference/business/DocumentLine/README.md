# business.DocumentLine

An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_documentline`.
- Source: [Declaration](../../../../apps/business/models.py#L542).
- Default ordering: `["position"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [document](document.md) | `ForeignKey` | Links this business.DocumentLine record to its associated document (business.Document). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [position](position.md) | `PositiveSmallIntegerField` | The sequence/order of this child row within its parent, not an employee job position when stored as a number. |
| [article](article.md) | `ForeignKey` | Links this business.DocumentLine record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [packaging](packaging.md) | `ForeignKey` | Links this business.DocumentLine record to its associated packaging (business.Packaging). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [qty](qty.md) | `DecimalField` | The quantity of article/packaging units carried by this document or stock movement. |
| [unit_price](unit_price.md) | `DecimalField` | The agreed price for one unit on this transaction line/movement. |
| [line_discount_rate](line_discount_rate.md) | `DecimalField` | The discount percentage applied to this commercial document line. |
| [line_total](line_total.md) | `BigIntegerField` | The calculated amount for this line after its line discount, before document-level adjustments. |
| [qty_delivered](qty_delivered.md) | `DecimalField` | The quantity already fulfilled through linked delivery/receipt lines, used to compute the remaining quantity convertible from the source. |
| [qty_returned](qty_returned.md) | `DecimalField` | The quantity already returned through linked return lines, used to prevent returning more than the eligible quantity. |
| [source_line](source_line.md) | `ForeignKey` | The preceding document line from which this line was converted, preserving fulfillment/return lineage and remaining-quantity checks. |
| [promotion](promotion.md) | `ForeignKey` | Links this business.DocumentLine record to its associated promotion (business.Promotion). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [item()](../../../../apps/business/models.py#L562).

## Computed properties (not stored fields)

### item

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L562)

```python
def item(self):
        return self.article or self.packaging
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.DocumentLine.source_line](source_line.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
