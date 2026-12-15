# business.Operation.counter_treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The opposite account for a transfer, paired with treasury; its debit/credit effect is applied by the transfer service.

**Model context:** A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

## Definition

- Display label: **Contrepartie**.
- Django type: `ForeignKey`.
- Model attribute: `counter_treasury`; stored value attribute: `counter_treasury_id`.
- Database column: `counter_treasury_id` in `business_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../../treasury/Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L662).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
counter_treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT,
                                         related_name="+", verbose_name="Contrepartie")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
