# treasury.MobileMoneyAccount.base_url

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Approved fixed HTTPS provider endpoint; arbitrary hosts and redirects are refused.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **base url**.
- Django type: `URLField`.
- Model attribute: `base_url`; stored value attribute: `base_url`.
- Database column: `base_url` in `treasury_mobilemoneyaccount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"https://momoapi.momo.africa"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.URLValidator`: regex=re.compile('^(?:[a-z0-9.+-]*)://(?:[^\\s:@/]+(?::[^\\s:@/]*)?@)?(?:(?:0|25[0-5]|2[0-4][0-9]|1[0-9]?[0-9]?|[1-9][0-9]?)(?:\\.(?:0|25[0-5]|2[0-4][0-9]|1[0-9]?[0-9]?|[1-9][0-9]?)){3}|\\[[0-9a-f:.]+\\]|([a-z¡-\uffff, re.IGNORECASE), code=invalid, message=Saisissez une URL valide..
- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L284).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
base_url=models.URLField(default='https://momoapi.momo.africa')
```

---

[How the modules communicate](../../99-intermodule-communication.md)
