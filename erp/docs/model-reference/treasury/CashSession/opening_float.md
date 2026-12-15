# treasury.CashSession.opening_float

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The cash float recorded at the start of the transport cashier session.

**Model context:** A transport cashier’s planned/open/closed/settled shift, with collection totals and cash-count reconciliation.

## Definition

- Display label: **Fond**.
- Django type: `BigIntegerField`.
- Model attribute: `opening_float`; stored value attribute: `opening_float`.
- Database column: `opening_float` in `treasury_cashsession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L81).
- ORM reference: [create()](../../../../apps/treasury/services.py#L140).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
opening_float = models.BigIntegerField("Fond", default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
