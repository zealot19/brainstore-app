# business.Operation.treasury_operations

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shared treasury movements produced by this commercial operation/settlement, retained to trace and reverse its financial effects.

**Model context:** A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

## Definition

- Display label: **treasury operations**.
- Django type: `ManyToManyField`.
- Model attribute: `treasury_operations`; stored value attribute: `treasury_operations`.
- Storage: association rows in the intermediate table, not a scalar column on the owner.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- SQL nullability on the owner: not applicable to this many-to-many association.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- For a many-to-many field, blank controls selection validation; null/column flags do not represent a nullable column on the owner table.

## Relationship

- Target: [treasury.Operation](../../treasury/Operation/README.md).
- Cardinality: **many to many**.
- Reverse accessor configuration: `"_business_operation_treasury_operations_+"` (`+` suppresses a reverse accessor).
- Intermediate model: [business.Operation_treasury_operations](../Operation_treasury_operations/README.md).

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L678).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
treasury_operations = models.ManyToManyField("treasury.Operation", blank=True, related_name="+", editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
