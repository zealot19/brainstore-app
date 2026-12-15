# sessions.Session.session_data

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Django’s encoded/signed serialized session state. It is not a readable JSON preference field and must be handled by the configured session backend.

**Model context:** Django’s signed/encoded server-side session data and expiry; application session tracking is in iam.UserSession.

## Definition

- Display label: **données de session**.
- Django type: `TextField`.
- Model attribute: `session_data`; stored value attribute: `session_data`.
- Database column: `session_data` in `django_session`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/base_session.py#L29).
- Declared on `sessions.AbstractBaseSession`; included here because the concrete model inherits/clones the field.
- Model behavior: [get_decoded()](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/base_session.py#L46).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
session_data = models.TextField(_("session data"))
```

---

[How the modules communicate](../../99-intermodule-communication.md)
