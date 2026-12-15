# payroll.PayslipLine.source_id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The originating record UUID paired with source_type. The service must resolve and scope it; the database cannot enforce a generic type/UUID pair as one foreign key.

**Model context:** An earning, deduction or employer-charge line preserving its source and rule revision.

## Definition

- Display label: **source id**.
- Django type: `UUIDField`.
- Model attribute: `source_id`; stored value attribute: `source_id`.
- Database column: `source_id` in `payroll_payslipline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **32** characters.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L188).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L278).
- ORM reference: [__init__()](../../../../apps/payroll/engine.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_id = models.UUIDField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
