# business.DocumentLine.document

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.DocumentLine record to its associated document (business.Document). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking.

## Definition

- Display label: **document**.
- Django type: `ForeignKey`.
- Model attribute: `document`; stored value attribute: `document_id`.
- Database column: `document_id` in `business_documentline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Document](../Document/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"lines"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L544).
- ORM reference: [__init__()](../../../../apps/business/documents.py#L408).
- ORM reference: [filter()](../../../../apps/business/reports.py#L438).
- ORM reference: [filter()](../../../../apps/business/stock.py#L34).
- ORM reference: [filter()](../../../../apps/business/stock.py#L53).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name="lines")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
