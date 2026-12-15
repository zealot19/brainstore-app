# business.BizSettingsVersion.user

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user who saved this commercial-settings revision.

**Model context:** A historical saved commercial-settings snapshot.

## Definition

- Display label: **user**.
- Django type: `ForeignKey`.
- Model attribute: `user`; stored value attribute: `user_id`.
- Database column: `user_id` in `business_bizsettingsversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [iam.User](../../iam/User/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L69).
- ORM reference: [create()](../../../../apps/business/views.py#L110).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
user = models.ForeignKey(dj_settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
