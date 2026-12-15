# payroll.Payment.beneficiary_kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Selects whether this disbursement is for an individual employee, HR partner, grouped payroll or an explicitly named other beneficiary.

**Model context:** An HR disbursement order linking its beneficiary/source/payslips to the shared treasury movement.

## Definition

- Display label: **Bénéficiaire**.
- Django type: `CharField`.
- Model attribute: `beneficiary_kind`; stored value attribute: `beneficiary_kind`.
- Database column: `beneficiary_kind` in `payroll_payment`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"PERSON"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| PERSON | Personnel |
| PARTNER | Partenaire |
| GROUP | Personnel (lot) |
| OTHER | Autre |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/payroll/models.py#L203).
- ORM reference: [create()](../../../../apps/payroll/services.py#L310).
- ORM reference: [create()](../../../../apps/payroll/services.py#L333).
- ORM reference: [create()](../../../../apps/payroll/services.py#L359).
- ORM reference: [create()](../../../../apps/payroll/services.py#L376).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
beneficiary_kind = models.CharField("Bénéficiaire", max_length=8, default="PERSON",
                                        choices=[("PERSON", "Personnel"), ("PARTNER", "Partenaire"), ("GROUP", "Personnel (lot)"),
                                                 ("OTHER", "Autre")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
