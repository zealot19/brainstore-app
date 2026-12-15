# core.Branch.analytic_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A branch’s analytic/reporting code shared with accounting context; it is not the branch UUID.

**Model context:** A shared company branch/site used to scope users, operations and reports across modules.

## Definition

- Display label: **Code analytique**.
- Django type: `CharField`.
- Model attribute: `analytic_code`; stored value attribute: `analytic_code`.
- Database column: `analytic_code` in `core_branch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L133).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
analytic_code = models.CharField("Code analytique", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
