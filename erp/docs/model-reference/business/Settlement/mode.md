# business.Settlement.mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The workflow mode selecting how the owning operation is processed. The exact stored codes and meanings are listed below.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **Mode**.
- Django type: `CharField`.
- Model attribute: `mode`; stored value attribute: `mode`.
- Database column: `mode` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CASH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CASH | Espèces |
| CHEQUE | Chèque |
| TRANSFER | Virement |
| DEPOSIT | Versement |
| MOBILE_MONEY | Mobile Money |
| BILL | Effet de commerce |
| OFFSET | Compensation |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L594).
- ORM reference: [create()](../../../../apps/business/payments.py#L179).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
mode = models.CharField("Mode", max_length=12, choices=PAY_MODES + [("OFFSET", "Compensation")], default="CASH")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
