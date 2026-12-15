# payroll.Payment.source_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The originating record UUID paired with source_type. The service must resolve and scope it; the database cannot enforce a generic type/UUID pair as one foreign key.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **source id**.
- Django type: `UUIDField`.
- Model attribute: `source_id`; stored value attribute: `source_id`.
- Database column: `source_id` in `payroll_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L217).
- ORM reference: [filter()](../../../../apps/hr/services.py#L565).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L243).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L244).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [filter()](../../../../apps/payroll/services.py#L369).
- ORM reference: [create()](../../../../apps/payroll/services.py#L376).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_id = models.UUIDField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
