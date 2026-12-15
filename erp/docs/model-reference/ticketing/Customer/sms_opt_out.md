# ticketing.Customer.sms_opt_out

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Excludes this customer from promotional SMS population where the service applies opt-out filtering.

**Model context:** A transport loyalty customer, with identity/contact details and accumulated points.

## Definition

- Display label: **Refuse les SMS promotionnels**.
- Django type: `BooleanField`.
- Model attribute: `sms_opt_out`; stored value attribute: `sms_opt_out`.
- Database column: `sms_opt_out` in `ticketing_customer`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/ticketing/models.py#L26).
- ORM reference: [filter()](../../../../apps/sms/services.py#L90).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
sms_opt_out = models.BooleanField("Refuse les SMS promotionnels", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
