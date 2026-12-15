# payroll.Payment.beneficiary_label

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The descriptive beneficiary identity used when no linked employee/HR partner supplies the displayed name.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **Bénéficiaire (libellé)**.
- Django type: `CharField`.
- Model attribute: `beneficiary_label`; stored value attribute: `beneficiary_label`.
- Database column: `beneficiary_label` in `payroll_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **160** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=160, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L210).
- Model behavior: [beneficiary_name()](../../../../apps/payroll/models.py#L231).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [create()](../../../../apps/payroll/services.py#L333).
- ORM reference: [create()](../../../../apps/payroll/services.py#L376).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
beneficiary_label = models.CharField("Bénéficiaire (libellé)", max_length=160, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
