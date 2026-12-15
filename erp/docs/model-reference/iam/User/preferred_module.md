# iam.User.preferred_module

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The user’s preferred landing module code; it does not independently grant module access.

**Model context:** An individual application account, with identity, authentication state, branch access and assigned profiles.

## Definition

- Display label: **Module ouvert à la connexion**.
- Django type: `CharField`.
- Model attribute: `preferred_module`; stored value attribute: `preferred_module`.
- Database column: `preferred_module` in `iam_user`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/iam/models.py#L186).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
preferred_module = models.CharField("Module ouvert à la connexion", max_length=20, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
