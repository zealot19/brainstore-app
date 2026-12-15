# treasury.Treasury.use_purchase

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the shared treasury account is offered/allowed for commercial purchase payments.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Achats**.
- Django type: `BooleanField`.
- Model attribute: `use_purchase`; stored value attribute: `use_purchase`.
- Database column: `use_purchase` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L47).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
use_purchase = models.BooleanField("Achats", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
