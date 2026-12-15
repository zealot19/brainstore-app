# treasury.Treasury.is_main

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks a treasury account as the principal account for its relevant selection context.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Principale**.
- Django type: `BooleanField`.
- Model attribute: `is_main`; stored value attribute: `is_main`.
- Database column: `is_main` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L36).
- ORM reference: [filter()](../../../../apps/treasury/screens.py#L339).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_main = models.BooleanField("Principale", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
