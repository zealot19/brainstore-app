# treasury.Operation.validated_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

When this record was approved/validated by its business workflow.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **validated at**.
- Django type: `DateTimeField`.
- Model attribute: `validated_at`; stored value attribute: `validated_at`.
- Database column: `validated_at` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L171).
- ORM reference: [create()](../../../../apps/treasury/momo.py#L157).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [create()](../../../../apps/treasury/services.py#L302).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
validated_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
