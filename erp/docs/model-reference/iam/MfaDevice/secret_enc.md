# iam.MfaDevice.secret_enc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Encrypted authenticator seed used by the established TOTP verifier; never expose it in exports, logs or model documentation values.

**Model context:** Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

## Definition

- Display label: **secret enc**.
- Django type: `BinaryField`.
- Model attribute: `secret_enc`; stored value attribute: `secret_enc`.
- Database column: `secret_enc` in `iam_mfadevice`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L313).
- ORM reference: [get_or_create()](../../../../apps/iam/mfa_views.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
secret_enc = models.BinaryField(editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
