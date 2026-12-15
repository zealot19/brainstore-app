# hr.Suspension.details

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The factual explanation supporting the suspension, separate from its coded reason and status.

**Model context:** A disciplinary/unpaid suspension with dates/duration and target payroll month.

## Definition

- Display label: **Plus de détails**.
- Django type: `TextField`.
- Model attribute: `details`; stored value attribute: `details`.
- Database column: `details` in `hr_suspension`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L725).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
details = models.TextField("Plus de détails", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
