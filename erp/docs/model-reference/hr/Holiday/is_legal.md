# hr.Holiday.is_legal

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks the non-working date interval’s configured legal/public-holiday category; it does not certify statutory correctness.

**Model context:** A non-working date range excluded by relevant HR calendar calculations.

## Definition

- Display label: **Fête légale**.
- Django type: `BooleanField`.
- Model attribute: `is_legal`; stored value attribute: `is_legal`.
- Database column: `is_legal` in `hr_holiday`.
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

- [Declaration](../../../../apps/hr/models.py#L412).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_legal = models.BooleanField("Fête légale", default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
