# espace.Task.priority

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The personal task’s priority code used to order/emphasize planned work; it is not transport-rule selection priority.

**Model context:** A personal dated calendar task or reusable task template, with completion/reminder state.

## Definition

- Display label: **Priorité**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `priority`; stored value attribute: `priority`.
- Database column: `priority` in `espace_task`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `3`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| 1 | Très basse |
| 2 | Basse |
| 3 | Normale |
| 4 | Haute |
| 5 | Très haute |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/espace/models.py#L26).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
priority = models.PositiveSmallIntegerField("Priorité", choices=PRIORITIES, default=3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
