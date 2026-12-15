# courier.Parcel.payment_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The selected tender/payment method used to interpret the transaction; selecting a mode alone does not collect money.

**Model context:** A freight shipment from origin to destination, with dispatch, receipt, damage/loss and handover quantities.

## Definition

- Display label: **Mode**.
- Django type: `CharField`.
- Model attribute: `payment_mode`; stored value attribute: `payment_mode`.
- Database column: `payment_mode` in `courier_parcel`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CASH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L79).
- Model behavior: [get_payment_mode_display()](../../../../apps/courier/models.py#L100).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
payment_mode = models.CharField("Mode", max_length=10, default="CASH")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
