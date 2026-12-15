# auth.Permission.codename

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Django permission’s machine-readable action code within its content type.

**Model context:** Django’s framework model permission identified by content type and codename.

## Definition

- Display label: **nom de code**.
- Django type: `CharField`.
- Model attribute: `codename`; stored value attribute: `codename`.
- Database column: `codename` in `auth_permission`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=100, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L69).
- Model behavior: [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/auth/models.py#L82).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
codename = models.CharField(_("codename"), max_length=100)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
