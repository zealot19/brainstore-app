# business.Settlement.credit_note

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.Settlement record to its associated document (business.Document). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A customer/supplier receipt/payment or credit/deposit treatment linked to shared treasury movements.

## Definition

- Display label: **credit note**.
- Django type: `ForeignKey`.
- Model attribute: `credit_note`; stored value attribute: `credit_note_id`.
- Database column: `credit_note_id` in `business_settlement`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Relationship

- Target: [business.Document](../Document/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L604).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L367).
- ORM reference: [filter()](../../../../apps/business/documents.py#L61).
- ORM reference: [filter()](../../../../apps/business/documents.py#L75).
- ORM reference: [create()](../../../../apps/business/payments.py#L179).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
credit_note = models.ForeignKey(Document, null=True, blank=True, on_delete=models.PROTECT, related_name="+",
                                    editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
