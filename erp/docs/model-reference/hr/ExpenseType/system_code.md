# hr.ExpenseType.system_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A stable seeded HR expense-category identifier used by automated payment generation.

**Model context:** An HR payment category and its accounting mapping.

## Definition

- Display label: **system code**.
- Django type: `CharField`.
- Model attribute: `system_code`; stored value attribute: `system_code`.
- Database column: `system_code` in `hr_expensetype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L244).
- Model behavior: [is_system()](../../../../apps/hr/models.py#L253).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L120).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L292).
- ORM reference: [get()](../../../../apps/payroll/services.py#L296).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
system_code = models.CharField(max_length=20, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
