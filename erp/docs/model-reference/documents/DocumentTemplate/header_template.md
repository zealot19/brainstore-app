# documents.DocumentTemplate.header_template

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this documents.DocumentTemplate record to its associated Modèle de document (documents.DocumentTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A company/branch document layout, its editable HTML and versioned parameters; selection can be limited to users.

## Definition

- Display label: **En-tête de page**.
- Django type: `ForeignKey`.
- Model attribute: `header_template`; stored value attribute: `header_template_id`.
- Database column: `header_template_id` in `documents_documenttemplate`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [documents.DocumentTemplate](README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L20).
- ORM reference: [filter()](../../../../apps/documents/services.py#L236).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
header_template = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+",
                                        verbose_name="En-tête de page")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
