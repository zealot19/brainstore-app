# trips.RuleCriteria.priority

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The rule’s selection priority; a smaller number has higher priority. Other match criteria/specificity determine which eligible rule is selected.

**Model context:** Abstract optional match criteria shared by commission and road-fee rules; blank criteria mean unrestricted matching.

## Definition

- Display label: **Priorité**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `priority`; stored value attribute: `priority`.
- Database column: `priority` in `trips_rulecriteria`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Abstract base: this model has no standalone database table; concrete descendants receive these field definitions.

**Source help text:** 1 = la plus forte.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/trips/models.py#L31).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
priority = models.PositiveSmallIntegerField("Priorité", default=1, validators=[MinValueValidator(1)],
                                                help_text="1 = la plus forte.")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
