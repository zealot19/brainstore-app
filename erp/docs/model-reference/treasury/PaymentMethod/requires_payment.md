# treasury.PaymentMethod.requires_payment

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the configured transport tender requires an actual payment rather than a free entitlement.

**Model context:** An enabled transport tender/mode and whether it requires an actual payment.

## Definition

- Display label: **Exige un paiement**.
- Django type: `BooleanField`.
- Model attribute: `requires_payment`; stored value attribute: `requires_payment`.
- Database column: `requires_payment` in `treasury_paymentmethod`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L249).
- ORM reference: [get_or_create()](../../../../apps/treasury/services.py#L447).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
requires_payment = models.BooleanField('Exige un paiement', default=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
