# iam.MfaDevice.recovery_hashes

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

One-way digests of unused single-use recovery codes, consumed atomically; plaintext codes are shown only at generation.

**Model context:** Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

## Definition

- Display label: **recovery hashes**.
- Django type: `JSONField`.
- Model attribute: `recovery_hashes`; stored value attribute: `recovery_hashes`.
- Database column: `recovery_hashes` in `iam_mfadevice`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L316).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L110).
- ORM reference: [get_or_create()](../../../../apps/iam/mfa_views.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
recovery_hashes = models.JSONField(default=list, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
