# contenttypes.ContentType.app_label

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Django application identifier used with the model name to locate a framework content type.

**Model context:** Django’s registry identifying a model by application label and model name.

## Definition

- Display label: **app label**.
- Django type: `CharField`.
- Model attribute: `app_label`; stored value attribute: `app_label`.
- Database column: `app_label` in `django_content_type`.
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

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L135).
- Model behavior: [model_class()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L165).
- Model behavior: [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L187).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
app_label = models.CharField(max_length=100)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
