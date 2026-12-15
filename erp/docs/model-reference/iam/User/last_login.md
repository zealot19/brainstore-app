# iam.User.last_login

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Django’s authentication last-login timestamp; the app also maintains its own login-tracking fields.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **dernière connexion**.
- Django type: `DateTimeField`.
- Model attribute: `last_login`; stored value attribute: `last_login`.
- Database column: `last_login` in `iam_user`.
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

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/base_user.py#L45).
- Declared on `auth.AbstractBaseUser`; included here because the concrete model inherits/clones the field.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_login = models.DateTimeField(_("last login"), blank=True, null=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
