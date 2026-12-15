# sms.SmsAccount.endpoint

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The SMS HTTP gateway URL to which the sender submits message requests.

**Model context:** The company SMS gateway configuration, encrypted API credential and application credit balance.

## Definition

- Display label: **Adresse de la passerelle**.
- Django type: `URLField`.
- Model attribute: `endpoint`; stored value attribute: `endpoint`.
- Database column: `endpoint` in `sms_smsaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.URLValidator`: regex=re.compile('^(?:[a-z0-9.+-]*)://(?:[^\\s:@/]+(?::[^\\s:@/]*)?@)?(?:(?:0|25[0-5]|2[0-4][0-9]|1[0-9]?[0-9]?|[1-9][0-9]?)(?:\\.(?:0|25[0-5]|2[0-4][0-9]|1[0-9]?[0-9]?|[1-9][0-9]?)){3}|\\[[0-9a-f:.]+\\]|([a-z¡-\uffff, re.IGNORECASE), code=invalid, message=Saisissez une URL valide..
- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L23).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
endpoint = models.URLField("Adresse de la passerelle", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
