# plateforme.PlatformOperatorGrant.user

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The account explicitly granted instance-local platform authority, separate from tenant profiles.

**Model context:** An explicit, instance-local grant of platform-level authority, separate from company profiles.

## Definition

- Display label: **user**.
- Django type: `OneToOneField`.
- Model attribute: `user`; stored value attribute: `user_id`.
- Database column: `user_id` in `plateforme_platformoperatorgrant`.
- Primary key: **True**; individually unique: **True**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **one to one**.
- Reverse accessor configuration: `"platform_operator_grant"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L195).
- ORM reference: [filter()](../../../../apps/iam/models.py#L208).
- ORM reference: [filter()](../../../../apps/iam/services/users.py#L17).
- ORM reference: [filter()](../../../../apps/plateforme/management/commands/platform_operator.py#L31).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user = models.OneToOneField(settings.AUTH_USER_MODEL, primary_key=True, on_delete=models.CASCADE,
                               related_name="platform_operator_grant")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
