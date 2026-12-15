# business.StockLot.company

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **company**.
- Django type: `ForeignKey`.
- Model attribute: `company`; stored value attribute: `company_id`.
- Database column: `company_id` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [core.Company](../../core/Company/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L324).
- ORM reference: [filter()](../../../../apps/business/reports.py#L203).
- ORM reference: [filter()](../../../../apps/business/reports.py#L232).
- ORM reference: [filter()](../../../../apps/business/reports.py#L454).
- ORM reference: [filter()](../../../../apps/business/screens.py#L433).
- ORM reference: [filter()](../../../../apps/business/screens.py#L577).
- ORM reference: [filter()](../../../../apps/business/stock.py#L26).
- ORM reference: [filter()](../../../../apps/business/stock.py#L51).
- ORM reference: [create()](../../../../apps/business/stock.py#L101).
- 5 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
