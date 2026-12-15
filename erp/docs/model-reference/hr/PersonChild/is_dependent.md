# hr.PersonChild.is_dependent

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this child is considered a dependent in the employee family context.

**Model context:** One child/dependent record used in family and payroll context.

## Definition

- Display label: **À charge**.
- Django type: `BooleanField`.
- Model attribute: `is_dependent`; stored value attribute: `is_dependent`.
- Database column: `is_dependent` in `hr_personchild`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L518).
- ORM reference: [create()](../../../../apps/hr/views.py#L137).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_dependent = models.BooleanField("À charge", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
