# business.Operation.side

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The debit/credit or movement direction selected by the owning accounting/commercial workflow.

**Model context:** A commercial expense, receipt, transfer or partner-account operation with linked shared treasury movements.

## Definition

- Display label: **Sens**.
- Django type: `CharField`.
- Model attribute: `side`; stored value attribute: `side`.
- Database column: `side` in `business_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"INCREASE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| INCREASE | Augmente le solde |
| DECREASE | Diminue le solde |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L668).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
side = models.CharField("Sens", max_length=8, default="INCREASE", blank=True,
                            choices=[("INCREASE", "Augmente le solde"), ("DECREASE", "Diminue le solde")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
