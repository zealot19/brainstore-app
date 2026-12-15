# sms.SmsList.type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The SMS-list population type selecting staff, customers, reservations, senders, recipients or manual contacts.

**Model context:** A dynamic or manually entered recipient list and its population filters.

## Definition

- Display label: **Type**.
- Django type: `CharField`.
- Model attribute: `type`; stored value attribute: `type`.
- Database column: `type` in `sms_smslist`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CREW | Personnels |
| CUSTOMERS | Clients |
| TICKETS | Réservations |
| SENDERS | Expéditeurs |
| RECIPIENTS | Destinataires |
| MANUAL | Manuelle |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L72).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
type = models.CharField("Type", max_length=10, choices=TYPES, default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
