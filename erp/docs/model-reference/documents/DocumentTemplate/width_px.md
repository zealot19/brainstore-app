# documents.DocumentTemplate.width_px

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The legacy template canvas width in pixels. Paper-specific output sizes are also configurable in PrintSettings in millimetres.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **Largeur (px)**.
- Django type: `PositiveIntegerField`.
- Model attribute: `width_px`; stored value attribute: `width_px`.
- Database column: `width_px` in `documents_documenttemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `750`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L26).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L129).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L132).
- ORM reference: [__init__()](../../../../apps/documents/views.py#L109).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
width_px = models.PositiveIntegerField("Largeur (px)", default=750, validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
