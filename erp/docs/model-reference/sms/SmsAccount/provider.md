# sms.SmsAccount.provider

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Selects no SMS transport or the configured HTTP gateway. Saving an HTTP provider can dispatch messages already queued by the service.

**Model context:** The company SMS gateway configuration, encrypted API credential and application credit balance.

## Definition

- Display label: **Fournisseur**.
- Django type: `CharField`.
- Model attribute: `provider`; stored value attribute: `provider`.
- Database column: `provider` in `sms_smsaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | Aucun (messages conservés en file) |
| HTTP | Passerelle HTTP (agrégateur) |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L22).
- ORM reference: [filter()](../../../../apps/transport/management/commands/booking_tick.py#L31).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
provider = models.CharField("Fournisseur", max_length=8, choices=PROVIDERS, default="NONE")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
