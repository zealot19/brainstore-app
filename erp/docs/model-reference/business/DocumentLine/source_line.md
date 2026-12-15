# business.DocumentLine.source_line

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The preceding document line from which this line was converted, preserving fulfillment/return lineage and remaining-quantity checks.

**Model context:** An article/packaging quantity and price in a commercial document, with source/fulfilled/returned tracking.

## Definition

- Display label: **source line**.
- Django type: `ForeignKey`.
- Model attribute: `source_line`; stored value attribute: `source_line_id`.
- Database column: `source_line_id` in `business_documentline`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.DocumentLine](README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L555).
- ORM reference: [__init__()](../../../../apps/business/documents.py#L408).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_line = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
