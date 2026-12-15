# business.Document.payment_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Mode de paiement**.
- Django type: `CharField`.
- Model attribute: `payment_mode`; stored value attribute: `payment_mode`.
- Database column: `payment_mode` in `business_document`.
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

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L475).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payment_mode = models.CharField("Mode de paiement", max_length=12, choices=PAY_MODES, default="CASH")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
