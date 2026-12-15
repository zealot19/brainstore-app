# hr.CareerMove.effective_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date from which a promotion/reclassification is intended to affect the employment contract.

**Model context:** A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.

## Definition

- Display label: **Date d'effet**.
- Django type: `DateField`.
- Model attribute: `effective_date`; stored value attribute: `effective_date`.
- Database column: `effective_date` in `hr_careermove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L740).
- ORM reference: [filter()](../../../../apps/hr/services.py#L418).
- ORM reference: [filter()](../../../../apps/hr/services.py#L472).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
effective_date = models.DateField("Date d'effet")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
