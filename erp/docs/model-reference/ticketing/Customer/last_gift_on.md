# ticketing.Customer.last_gift_on

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date of the customer’s most recently recorded loyalty reward redemption.

**Model context:** A transport loyalty customer, with identity/contact details and accumulated points.

## Definition

- Display label: **Dernier cadeau**.
- Django type: `DateField`.
- Model attribute: `last_gift_on`; stored value attribute: `last_gift_on`.
- Database column: `last_gift_on` in `ticketing_customer`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L25).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_gift_on = models.DateField("Dernier cadeau", null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
