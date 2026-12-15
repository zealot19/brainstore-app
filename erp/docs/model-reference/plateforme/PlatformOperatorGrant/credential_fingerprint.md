# plateforme.PlatformOperatorGrant.credential_fingerprint

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A fingerprint identifying the credential associated with the operator grant; it is not that credential’s secret.

**Model context:** An explicit, instance-local grant of platform-level authority, separate from company profiles.

## Definition

- Display label: **credential fingerprint**.
- Django type: `CharField`.
- Model attribute: `credential_fingerprint`; stored value attribute: `credential_fingerprint`.
- Database column: `credential_fingerprint` in `plateforme_platformoperatorgrant`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `""`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L198).
- ORM reference: [filter()](../../../../apps/iam/models.py#L208).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
credential_fingerprint = models.CharField(max_length=64, blank=True, default="", editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
