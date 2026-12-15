# espace.UserPreference.key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The preference name identifying this setting within the user’s preference records.

**Model context:** A named preference value belonging to one user.

## Definition

- Display label: **key**.
- Django type: `CharField`.
- Model attribute: `key`; stored value attribute: `key`.
- Database column: `key` in `espace_userpreference`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/espace/models.py#L11).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
key = models.CharField(max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
