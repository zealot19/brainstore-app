# hr.SalaryBase.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** A named, optionally capped sum of selected earnings used as a deduction/calculation base.

## Definition

- Display label: **Code**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `hr_salarybase`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L347).
- Model behavior: [__str__()](../../../../apps/hr/models.py#L357).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L166).
- ORM reference: [filter()](../../../../apps/hr/services.py#L168).
- ORM reference: [filter()](../../../../apps/hr/services.py#L342).
- ORM reference: [filter()](../../../../apps/hr/views.py#L36).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField("Code", max_length=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
