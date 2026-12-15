# documents.DocumentTemplate.source

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The editable/saved HTML template source used to render this document type’s supplied properties. It is document markup, not a payroll formula or executable arbitrary server code.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **Source**.
- Django type: `TextField`.
- Model attribute: `source`; stored value attribute: `source`.
- Database column: `source` in `documents_documenttemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L28).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L129).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L132).
- ORM reference: [__init__()](../../../../apps/documents/views.py#L109).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source = models.TextField("Source", blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
