# dataio.ImportRoutineField.position

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The sequence/order of this child row within its parent, not an employee job position when stored as a number.

**Model context:** One source-column-to-model-field mapping, with its conversion rule.

## Definition

- Display label: **position**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `position`; stored value attribute: `position`.
- Database column: `position` in `dataio_importroutinefield`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L38).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L141).
- ORM reference: [create()](../../../../apps/dataio/services.py#L344).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
position = models.PositiveSmallIntegerField(default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
