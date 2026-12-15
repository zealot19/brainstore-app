# treasury.ExplanationRequest.due_hours

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The permitted response delay in hours for a cash-explanation request.

**Model context:** A formal request to explain a cash discrepancy, with due time and response state.

## Definition

- Display label: **Délai (h)**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `due_hours`; stored value attribute: `due_hours`.
- Database column: `due_hours` in `treasury_explanationrequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `48`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L120).
- ORM reference: [create()](../../../../apps/treasury/services.py#L222).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
due_hours = models.PositiveSmallIntegerField("Délai (h)", default=48)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
