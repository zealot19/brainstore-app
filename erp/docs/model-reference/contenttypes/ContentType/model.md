# contenttypes.ContentType.model

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Django’s lower-case model identifier paired with app_label in ContentType.

**Model context:** Django’s registry identifying a model by application label and model name.

## Definition

- Display label: **nom de la classe python du modèle**.
- Django type: `CharField`.
- Model attribute: `model`; stored value attribute: `model`.
- Database column: `model` in `django_content_type`.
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

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L136).
- Model behavior: [name()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L149).
- Model behavior: [app_labeled_name()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L156).
- Model behavior: [model_class()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L165).
- Model behavior: [natural_key()](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L187).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
model = models.CharField(_("python model class name"), max_length=100)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
