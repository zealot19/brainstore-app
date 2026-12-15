# iam.PasswordResetToken.token_hash

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The hash of the reset/activation bearer token; the original token is not stored as recoverable plaintext here.

**Model context:** A hashed, expiring, single-use token record for account activation or password reset.

## Definition

- Display label: **token hash**.
- Django type: `CharField`.
- Model attribute: `token_hash`; stored value attribute: `token_hash`.
- Database column: `token_hash` in `iam_passwordresettoken`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L302).
- ORM reference: [create()](../../../../apps/iam/services/passwords.py#L55).
- ORM reference: [filter()](../../../../apps/iam/services/passwords.py#L61).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
token_hash = models.CharField(max_length=64, unique=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
