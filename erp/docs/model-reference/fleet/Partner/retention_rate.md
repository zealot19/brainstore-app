# fleet.Partner.retention_rate

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The percentage of an external fleet partner’s revenue retained by the company, used as an input to trip revenue calculations.

**Model context:** A vehicle owner/operator partner, including the company’s own fleet and revenue-retention settings.

## Definition

- Display label: **Taux retenu**.
- Django type: `DecimalField`.
- Model attribute: `retention_rate`; stored value attribute: `retention_rate`.
- Database column: `retention_rate` in `fleet_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **6** total digits, **3** decimal places.

**Source help text:** Part conservée par la compagnie sur la recette.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=100, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L23).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
retention_rate = models.DecimalField("Taux retenu", max_digits=6, decimal_places=3, default=0, validators=RATE,
                                         help_text="Part conservée par la compagnie sur la recette.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
