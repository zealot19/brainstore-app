# transport.Settings.explanation_due_hours

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The default response deadline in hours for generated cash-explanation requests.

**Model context:** Company transport policy: numbering, loyalty, archiving, account mapping, cash controls, tickets, parcels and departure rules.

## Definition

- Display label: **Délai de réponse (h)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `explanation_due_hours`; stored value attribute: `explanation_due_hours`.
- Database column: `explanation_due_hours` in `transport_settings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `48`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=720, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/transport/models.py#L62).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
explanation_due_hours = models.PositiveSmallIntegerField("Délai de réponse (h)", default=48, validators=[MinValueValidator(1), MaxValueValidator(720)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
