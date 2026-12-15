# hr.SalaryCategory.sector

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The sector/classification attached to a salary-grid category.

**Model context:** A pay-grid category and its approved minimum salary.

## Definition

- Display label: **Convention**.
- Django type: `CharField`.
- Model attribute: `sector`; stored value attribute: `sector`.
- Database column: `sector` in `hr_salarycategory`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"Transport"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L143).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sector = models.CharField("Convention", max_length=40, blank=True, default="Transport")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
