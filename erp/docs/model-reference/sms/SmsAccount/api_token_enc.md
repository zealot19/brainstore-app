# sms.SmsAccount.api_token_enc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The encrypted SMS gateway API credential used to authorize external submissions.

**Model context:** The company SMS gateway configuration, encrypted API credential and application credit balance.

## Definition

- Display label: **api token enc**.
- Django type: `BinaryField`.
- Model attribute: `api_token_enc`; stored value attribute: `api_token_enc`.
- Database column: `api_token_enc` in `sms_smsaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L24).
- Model behavior: [set_token()](../../../../apps/sms/models.py#L29).
- Model behavior: [get_token()](../../../../apps/sms/models.py#L32).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
api_token_enc = models.BinaryField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
