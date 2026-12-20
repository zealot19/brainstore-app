# treasury.MobileMoneyAccount.credentials_enc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Encrypted per-product merchant credentials; never echo these values in forms or exports.

**Model context:** Company merchant configuration for provider-confirmed treasury collections/refunds, with encrypted credentials and an explicitly selected provider endpoint.

## Definition

- Display label: **credentials enc**.
- Django type: `BinaryField`.
- Model attribute: `credentials_enc`; stored value attribute: `credentials_enc`.
- Database column: `credentials_enc` in `treasury_mobilemoneyaccount`.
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

- [Declaration](../../../../apps/treasury/models.py#L286).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
credentials_enc=models.BinaryField(null=True,blank=True,editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
