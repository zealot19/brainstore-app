# iam.UserSession.user_agent

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The client/browser identifier captured for request/session audit evidence.

**Model context:** An instance-local application session used for inactivity locking, session limits and remote closure.

## Definition

- Display label: **user agent**.
- Django type: `CharField`.
- Model attribute: `user_agent`; stored value attribute: `user_agent`.
- Database column: `user_agent` in `iam_usersession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **255** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=255, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L257).
- Model behavior: [device()](../../../../apps/iam/models.py#L273).
- ORM reference: [create()](../../../../apps/iam/services/sessions.py#L34).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user_agent = models.CharField(max_length=255, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
