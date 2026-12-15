# business.StockLot

The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_stocklot`.
- Source: [Declaration](../../../../apps/business/models.py#L322).
- Default ordering: `["warehouse__code", "location"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [article](article.md) | `ForeignKey` | Links this business.StockLot record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [packaging](packaging.md) | `ForeignKey` | Links this business.StockLot record to its associated packaging (business.Packaging). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [warehouse](warehouse.md) | `ForeignKey` | Links this business.StockLot record to its associated warehouse (business.Warehouse). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [location](location.md) | `CharField` | The physical location identifier within a warehouse/parking context. |
| [qty_on_hand](qty_on_hand.md) | `DecimalField` | The current on-hand quantity for this article/packaging lot and warehouse/location combination. |
| [unit_cost](unit_cost.md) | `DecimalField` | The cost assigned to one stock unit for valuation and margin calculations. |
| [deposit_date](deposit_date.md) | `DateField` | The date this stock lot entered storage; it supports lot history and expiry calculations. |
| [expiry_date](expiry_date.md) | `DateField` | The stock lot’s expiry date used to identify expired/perishable inventory. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### biz_lot_one_item

```json
{
  "type": "CheckConstraint",
  "name": "biz_lot_one_item",
  "fields": [],
  "definition": {
    "name": "biz_lot_one_item",
    "condition": "(OR: (AND: ('article__isnull', False), ('packaging__isnull', True)), (AND: ('article__isnull', True), ('packaging__isnull', False)))"
  }
}
```


Additional model indexes:

```json
[
  {
    "name": "business_st_article_c32a9f_idx",
    "fields": [
      "article",
      "warehouse",
      "expiry_date",
      "deposit_date"
    ]
  }
]
```

## Declared model methods

- [item()](../../../../apps/business/models.py#L343).
- [state()](../../../../apps/business/models.py#L347).

## Computed properties (not stored fields)

### item

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L343)

```python
def item(self):
        return self.article or self.packaging
```

### state

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/business/models.py#L347)

```python
def state(self):
        if self.qty_on_hand <= 0:
            return "EMPTY"
        if self.expiry_date and self.expiry_date < timezone.localdate():
            return "EXPIRED"
        return "AVAILABLE"
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.StockMove.lot](../StockMove/lot.md)

---

[How the modules communicate](../../99-intermodule-communication.md)
