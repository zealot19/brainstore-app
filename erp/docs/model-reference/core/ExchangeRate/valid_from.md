# core.ExchangeRate.valid_from

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The beginning of the period in which this rate/rule/plan can be selected.

**Model context:** A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history.

## Definition

- Display label: **valid from**.
- Django type: `DateTimeField`.
- Model attribute: `valid_from`; stored value attribute: `valid_from`.
- Database column: `valid_from` in `core_exchangerate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L177).
- ORM reference: [create()](../../../../apps/core/services/references.py#L28).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
valid_from = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
