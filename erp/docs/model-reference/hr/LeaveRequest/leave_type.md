# hr.LeaveRequest.leave_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category of employee leave request, used by its entitlement/approval rules.

**Model context:** A requested/approved employee leave period and any associated allowance payout details.

## Definition

- Display label: **Type de congé**.
- Django type: `CharField`.
- Model attribute: `leave_type`; stored value attribute: `leave_type`.
- Database column: `leave_type` in `hr_leaverequest`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"ANNUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| ANNUAL | Congé annuel |
| MATERNITY | Congé maternité |
| SICK | Congé maladie |
| ACCIDENT | Congé accident |
| TRAINING | Congé formation |
| UNPAID | Congé sans solde |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L686).
- ORM reference: [__init__()](../../../../apps/espace/views.py#L381).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
leave_type = models.CharField("Type de congé", max_length=10, choices=LEAVE_TYPES, default="ANNUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
