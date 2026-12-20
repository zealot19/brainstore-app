# iam.MfaDevice.last_counter

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Highest accepted TOTP time counter, advanced atomically to prevent reuse of the same proof.

**Model context:** Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

## Definition

- Display label: **last counter**.
- Django type: `BigIntegerField`.
- Model attribute: `last_counter`; stored value attribute: `last_counter`.
- Database column: `last_counter` in `iam_mfadevice`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `-1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L315).
- ORM reference: [filter()](../../../../apps/iam/mfa.py#L105).
- ORM reference: [get_or_create()](../../../../apps/iam/mfa_views.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_counter = models.BigIntegerField(default=-1)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
