# documents.DocumentTemplate.doc_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The document-rendering type key used to match this layout to tickets, payslips, receipts or reports and their available property context.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **Type de document**.
- Django type: `CharField`.
- Model attribute: `doc_type`; stored value attribute: `doc_type`.
- Database column: `doc_type` in `documents_documenttemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L16).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L129).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L132).
- ORM reference: [filter()](../../../../apps/documents/screens.py#L63).
- ORM reference: [filter()](../../../../apps/documents/screens.py#L64).
- ORM reference: [filter()](../../../../apps/documents/services.py#L183).
- ORM reference: [filter()](../../../../apps/documents/services.py#L238).
- ORM reference: [__init__()](../../../../apps/documents/views.py#L109).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
doc_type = models.CharField("Type de document", max_length=30)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
