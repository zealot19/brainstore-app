# business.Document.direction

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The purchase/sale, inbound/outbound or synchronization direction selecting the owning workflow. Exact stored choices below define the valid directions.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **direction**.
- Django type: `CharField`.
- Model attribute: `direction`; stored value attribute: `direction`.
- Database column: `direction` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| SALE | Vente |
| PURCHASE | Achat |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L444).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L293).
- ORM reference: [filter()](../../../../apps/accounting/imports.py#L375).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L127).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L588).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L633).
- ORM reference: [filter()](../../../../apps/business/documents.py#L38).
- ORM reference: [__init__()](../../../../apps/business/documents.py#L366).
- ORM reference: [filter()](../../../../apps/business/documents.py#L402).
- 5 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
direction = models.CharField(max_length=8, choices=DIRECTIONS, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
