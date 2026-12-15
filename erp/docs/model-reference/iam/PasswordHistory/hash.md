# iam.PasswordHistory.hash

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A prior encoded password hash retained for password-reuse comparisons; never a recoverable old password.

**Model context:** A historical password hash used to prevent reuse; it is not a recoverable password.

## Definition

- Display label: **hash**.
- Django type: `CharField`.
- Model attribute: `hash`; stored value attribute: `hash`.
- Database column: `hash` in `iam_passwordhistory`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **255** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=255, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L281).
- ORM reference: [create()](../../../../apps/iam/services/passwords.py#L35).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
hash = models.CharField(max_length=255)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
