# business.CashCount.counts

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The denomination-code to count mapping entered for this physical cash count; counted_total is calculated from these quantities.

**Model context:** A recorded denomination count, expected balance and discrepancy for a treasury account.

## Definition

- Display label: **counts**.
- Django type: `JSONField`.
- Model attribute: `counts`; stored value attribute: `counts`.
- Database column: `counts` in `business_cashcount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L697).
- ORM reference: [create()](../../../../apps/business/payments.py#L318).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
counts = models.JSONField(default=dict)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
