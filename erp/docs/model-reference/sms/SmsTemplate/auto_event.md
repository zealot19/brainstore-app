# sms.SmsTemplate.auto_event

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The business-event identifier used to select/trace an automatic SMS template or message.

**Model context:** A reusable SMS body, optionally selected for an automatic business event.

## Definition

- Display label: **Déclencheur**.
- Django type: `CharField`.
- Model attribute: `auto_event`; stored value attribute: `auto_event`.
- Database column: `auto_event` in `sms_smstemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **16** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | Désactivé |
| NEW_TICKET | Nouvelle réservation |
| NEW_BAGGAGE | Nouveau bagage |
| NEW_PARCEL | Nouveau colis |
| PARCEL_RECEIVED | Colis reçu |
| TRIP_LATE | Retard voyage |
| TRIP_CANCELLED | Annulation voyage |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=16, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L55).
- ORM reference: [filter()](../../../../apps/sms/screens.py#L89).
- ORM reference: [filter()](../../../../apps/sms/services.py#L63).
- ORM reference: [get_or_create()](../../../../apps/transport/seeds.py#L38).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
auto_event = models.CharField("Déclencheur", max_length=16, choices=EVENTS, default="NONE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
