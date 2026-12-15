# hr.ContractType.max_total_months

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The maximum combined duration of a contract and its renewals under the configured contract type.

**Model context:** A contract category with duration, renewal and maximum-term limits.

## Definition

- Display label: **Durée maximale cumulée (mois)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `max_total_months`; stored value attribute: `max_total_months`.
- Database column: `max_total_months` in `hr_contracttype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L227).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L136).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
max_total_months = models.PositiveSmallIntegerField("Durée maximale cumulée (mois)", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
