# iam.MfaDevice.enabled_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Time enrollment was completed with a valid authenticator proof.

**Model context:** Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

## Definition

- Display label: **enabled at**.
- Django type: `DateTimeField`.
- Model attribute: `enabled_at`; stored value attribute: `enabled_at`.
- Database column: `enabled_at` in `iam_mfadevice`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L314).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L55).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L68).
- ORM reference: [filter()](../../../../apps/iam/mfa_views.py#L45).
- ORM reference: [get_or_create()](../../../../apps/iam/mfa_views.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
enabled_at = models.DateTimeField(null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
