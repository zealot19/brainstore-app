# sessions.Session.session_key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The framework’s unique session identifier used by the browser cookie to reference server-side state. It is a credential and must not be published.

**Model context:** Django’s signed/encoded server-side session data and expiry; application session tracking is in iam.UserSession.

## Definition

- Display label: **clé de session**.
- Django type: `CharField`.
- Model attribute: `session_key`; stored value attribute: `session_key`.
- Database column: `session_key` in `django_session`.
- Primary key: **True**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/base_session.py#L28).
- Declared on `sessions.AbstractBaseSession`; included here because the concrete model inherits/clones the field.
- Model behavior: [__str__()](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/base_session.py#L39).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
session_key = models.CharField(_("session key"), max_length=40, primary_key=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
