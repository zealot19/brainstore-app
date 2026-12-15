# business.Document.exported_at

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded accounting-export/integration marker on the commercial document. Creating a document alone does not guarantee a validated ledger entry.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **exported at**.
- Django type: `DateTimeField`.
- Model attribute: `exported_at`; stored value attribute: `exported_at`.
- Database column: `exported_at` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L502).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
exported_at = models.DateTimeField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
