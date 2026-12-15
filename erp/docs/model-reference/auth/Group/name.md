# auth.Group.name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable name used to identify the record in lists and selections.

**Model context:** Django’s framework permission group; application company profiles are separate iam.Profile records.

## Definition

- Display label: **nom**.
- Django type: `CharField`.
- Model attribute: `name`; stored value attribute: `name`.
- Database column: `name` in `auth_group`.
- Primary key: **False**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **150** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=150, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L120).
- Model behavior: [__str__()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L133).
- Model behavior: [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L136).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
name = models.CharField(_("name"), max_length=150, unique=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
