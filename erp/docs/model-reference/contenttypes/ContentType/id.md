# contenttypes.ContentType.id

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code.

**Model context:** Django’s registry identifying a model by application label and model name.

## Definition

- Display label: **ID**.
- Django type: `AutoField`.
- Model attribute: `id`; stored value attribute: `id`.
- Database column: `id` in `django_content_type`.
- Primary key: **True**; individually unique: **True**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- The database allocates this automatic numeric key; it has no application callable default.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../.venv/lib/python3.14/site-packages/django/contrib/contenttypes/models.py#L134).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

---

[How the modules communicate](../../99-intermodule-communication.md)
