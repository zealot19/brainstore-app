# business.Document.advance_operation

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The shared treasury movement produced for the document’s advance, used to prevent losing/duplicating its financial effect.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **advance operation**.
- Django type: `ForeignKey`.
- Model attribute: `advance_operation`; stored value attribute: `advance_operation_id`.
- Database column: `advance_operation_id` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Relationship

- Target: [treasury.Operation](../../treasury/Operation/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L480).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
advance_operation = models.ForeignKey("treasury.Operation", null=True, blank=True, on_delete=models.SET_NULL,
                                          related_name="+", editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
