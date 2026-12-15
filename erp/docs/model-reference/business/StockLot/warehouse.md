# business.StockLot.warehouse

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.StockLot record to its associated warehouse (business.Warehouse). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **warehouse**.
- Django type: `ForeignKey`.
- Model attribute: `warehouse`; stored value attribute: `warehouse_id`.
- Database column: `warehouse_id` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Warehouse](../Warehouse/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"lots"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L327).
- ORM reference: [create()](../../../../apps/business/stock.py#L101).
- ORM reference: [create()](../../../../apps/business/stock.py#L153).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name="lots")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
