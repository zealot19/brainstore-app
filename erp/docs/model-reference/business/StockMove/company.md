# business.StockMove.company

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **company**.
- Django type: `ForeignKey`.
- Model attribute: `company`; stored value attribute: `company_id`.
- Database column: `company_id` in `business_stockmove`.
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

- [Declaration](../../../../apps/business/models.py#L364).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L396).
- ORM reference: [filter()](../../../../apps/business/reports.py#L218).
- ORM reference: [filter()](../../../../apps/business/reports.py#L297).
- ORM reference: [filter()](../../../../apps/business/screens.py#L628).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).
- ORM reference: [filter()](../../../../apps/business/stock.py#L244).
- ORM reference: [filter()](../../../../apps/business/stock.py#L246).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
company = models.ForeignKey("core.Company", on_delete=models.CASCADE, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
