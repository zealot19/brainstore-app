# payroll.PayItemAssignment.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A manual earning assigned permanently or for a selected month to one contract.

## Definition

- Display label: **kind**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `payroll_payitemassignment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"VARIABLE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PERMANENT | Permanent |
| VARIABLE | Variable |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L23).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L271).
- ORM reference: [__init__()](../../../../apps/payroll/services.py#L274).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L286).
- ORM reference: [filter()](../../../../apps/payroll/views.py#L47).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField(max_length=10, choices=[("PERMANENT", "Permanent"), ("VARIABLE", "Variable")], default="VARIABLE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
