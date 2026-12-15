# hr.Partner.bank_domiciliation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The bank/domiciliation details for the HR organization receiving payments.

**Model context:** An HR organization receiving deductions (tax/social/mutual) or supplying external staff.

## Definition

- Display label: **Domiciliation bancaire**.
- Django type: `CharField`.
- Model attribute: `bank_domiciliation`; stored value attribute: `bank_domiciliation`.
- Database column: `bank_domiciliation` in `hr_partner`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L206).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
bank_domiciliation = models.CharField("Domiciliation bancaire", max_length=80, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
