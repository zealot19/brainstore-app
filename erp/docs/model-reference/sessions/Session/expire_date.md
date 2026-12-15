# sessions.Session.expire_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The framework session’s expiry timestamp, used to reject/prune expired server-side sessions.

**Model context:** Django’s signed/encoded server-side session data and expiry; application session tracking is in iam.UserSession.

## Definition

- Display label: **date d'expiration**.
- Django type: `DateTimeField`.
- Model attribute: `expire_date`; stored value attribute: `expire_date`.
- Database column: `expire_date` in `django_session`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/sessions/base_session.py#L30).
- Declared on `sessions.AbstractBaseSession`; included here because the concrete model inherits/clones the field.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
expire_date = models.DateTimeField(_("expire date"), db_index=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
