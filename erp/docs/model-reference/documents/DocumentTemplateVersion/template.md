# documents.DocumentTemplateVersion.template

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this documents.DocumentTemplateVersion record to its associated Modèle de document (documents.DocumentTemplate). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An immutable-style historical copy of one template revision’s source and parameters.

## Definition

- Display label: **template**.
- Django type: `ForeignKey`.
- Model attribute: `template`; stored value attribute: `template_id`.
- Database column: `template_id` in `documents_documenttemplateversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [documents.DocumentTemplate](../DocumentTemplate/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"versions"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L53).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L136).
- ORM reference: [create()](../../../../apps/documents/services.py#L214).
- ORM reference: [create()](../../../../apps/documents/services.py#L257).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
template = models.ForeignKey(DocumentTemplate, on_delete=models.CASCADE, related_name="versions")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
