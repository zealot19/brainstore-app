# hr.Contract.is_retired

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Records the contract holder’s retired-worker classification for applicable payroll rules.

**Model context:** An employee’s dated employment contract, organizational assignment, compensation and payment destination.

## Definition

- Display label: **En retraite**.
- Django type: `BooleanField`.
- Model attribute: `is_retired`; stored value attribute: `is_retired`.
- Database column: `is_retired` in `hr_contract`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L561).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_retired = models.BooleanField("En retraite", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
