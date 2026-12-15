# core.ExchangeRate.rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The conversion factor from this currency to the company-local monetary basis. A local currency is treated as one by Currency.rate.

**Model context:** A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history.

## Definition

- Display label: **Taux**.
- Django type: `DecimalField`.
- Model attribute: `rate`; stored value attribute: `rate`.
- Database column: `rate` in `core_exchangerate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **18** total digits, **6** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0.000001, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L176).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L106).
- ORM reference: [create()](../../../../apps/core/services/references.py#L28).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L47).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
rate = models.DecimalField("Taux", max_digits=18, decimal_places=6, validators=[MinValueValidator(Decimal("0.000001"))])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
