# payroll.Payment.source_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The originating business-record type used with source_id to trace a generated payroll payment/line; this pair is an application-level reference rather than an enforced foreign key.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **source type**.
- Django type: `CharField`.
- Model attribute: `source_type`; stored value attribute: `source_type`.
- Database column: `source_type` in `payroll_payment`.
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

- [Declaration](../../../../apps/payroll/models.py#L216).
- ORM reference: [filter()](../../../../apps/hr/services.py#L565).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L243).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L244).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [create()](../../../../apps/payroll/services.py#L333).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L352).
- ORM reference: [create()](../../../../apps/payroll/services.py#L359).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L369).
- 1 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_type = models.CharField(max_length=20, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
