# iam.User.password

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Django’s salted encoded password hash, managed through set_password/check_password. It is not a plaintext/recoverable password.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **mot de passe**.
- Django type: `CharField`.
- Model attribute: `password`; stored value attribute: `password`.
- Database column: `password` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **128** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=128, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L44).
- Declared on `auth.AbstractBaseUser`; included here because the concrete model inherits/clones the field.
- Model behavior: [set_password()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L93).
- Model behavior: [check_password()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L97).
- Model behavior: [acheck_password()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L111).
- Model behavior: [set_unusable_password()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L122).
- Model behavior: [has_usable_password()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L126).
- Model behavior: [_get_session_auth_hash()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L142).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
password = models.CharField(_("password"), max_length=128)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
