# documents.DocumentTemplate.current_version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The currently active saved revision of this formula/template; its historical revisions are separate rows.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **current version**.
- Django type: `PositiveIntegerField`.
- Model attribute: `current_version`; stored value attribute: `current_version`.
- Database column: `current_version` in `documents_documenttemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `1`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L29).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
current_version = models.PositiveIntegerField(default=1)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
