# documents.DocumentTemplateVersion.version

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The saved revision number of this historical template/formula snapshot; it is not a mutable BaseModel row-version counter.

**Model context:** An immutable-style historical copy of one template revision’s source and parameters.

## Definition

- Display label: **version**.
- Django type: `PositiveIntegerField`.
- Model attribute: `version`; stored value attribute: `version`.
- Database column: `version` in `documents_documenttemplateversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L54).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L136).
- ORM reference: [create()](../../../../apps/documents/services.py#L214).
- ORM reference: [create()](../../../../apps/documents/services.py#L257).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
version = models.PositiveIntegerField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)
