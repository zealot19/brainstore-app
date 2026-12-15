# core.Notification.user

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user to whom this notice is addressed and whose read state it records.

**Model context:** A notice addressed to one user, with a link to the record or action requiring attention.

## Definition

- Display label: **user**.
- Django type: `ForeignKey`.
- Model attribute: `user`; stored value attribute: `user_id`.
- Database column: `user_id` in `core_notification`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"notifications"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L210).
- ORM reference: [__init__()](../../../../apps/core/services/notifications.py#L7).
- ORM reference: [filter()](../../../../apps/ui/context_processors.py#L64).
- ORM reference: [filter()](../../../../apps/ui/views.py#L58).
- ORM reference: [filter()](../../../../apps/ui/views.py#L60).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notifications")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
