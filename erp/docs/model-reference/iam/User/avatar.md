# iam.User.avatar

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user’s stored profile image.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **avatar**.
- Django type: `ImageField`.
- Model attribute: `avatar`; stored value attribute: `avatar`.
- Database column: `avatar` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.
- File-storage destination rule: `"avatars/"`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L188).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
avatar = models.ImageField(upload_to="avatars/", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
