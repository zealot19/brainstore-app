# hr.WorkSchedule.label

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The display wording describing this record or transaction; it is separate from its technical identifier.

**Model context:** A weekly work-hour pattern, including daily time slots and night-work classification.

## Definition

- Display label: **Libellé**.
- Django type: `CharField`.
- Model attribute: `label`; stored value attribute: `label`.
- Database column: `label` in `hr_workschedule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L156).
- Model behavior: [__str__()](../../../../apps/hr/models.py#L167).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L145).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
label = models.CharField("Libellé", max_length=80)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
