# espace.Task.user

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user whose personal calendar owns this task or reusable template.

**Model context:** A personal dated calendar task or reusable task template, with completion/reminder state.

## Definition

- Display label: **user**.
- Django type: `ForeignKey`.
- Model attribute: `user`; stored value attribute: `user_id`.
- Database column: `user_id` in `espace_task`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"tasks"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/espace/models.py#L24).
- ORM reference: [filter()](../../../../apps/espace/forms.py#L31).
- ORM reference: [filter()](../../../../apps/espace/views.py#L58).
- ORM reference: [filter()](../../../../apps/espace/views.py#L265).
- ORM reference: [filter()](../../../../apps/espace/views.py#L275).
- ORM reference: [filter()](../../../../apps/espace/views.py#L276).
- ORM reference: [filter()](../../../../apps/espace/views.py#L277).
- ORM reference: [filter()](../../../../apps/espace/views.py#L296).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
