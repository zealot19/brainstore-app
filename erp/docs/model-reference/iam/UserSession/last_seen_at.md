# iam.UserSession.last_seen_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The tracked session’s last observed activity, used for locking/expiry decisions.

**Model context:** An instance-local application session used for inactivity locking, session limits and remote closure.

## Definition

- Display label: **last seen at**.
- Django type: `DateTimeField`.
- Model attribute: `last_seen_at`; stored value attribute: `last_seen_at`.
- Database column: `last_seen_at` in `iam_usersession`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `django.utils.timezone.now` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L255).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_seen_at = models.DateTimeField(default=timezone.now)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
