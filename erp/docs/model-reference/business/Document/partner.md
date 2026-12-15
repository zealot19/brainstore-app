# business.Document.partner

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.Document record to its associated partner (business.Partner). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Tiers**.
- Django type: `ForeignKey`.
- Model attribute: `partner`; stored value attribute: `partner_id`.
- Database column: `partner_id` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Partner](../Partner/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"documents"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L450).
- ORM reference: [filter()](../../../../apps/business/docscreens.py#L588).
- ORM reference: [filter()](../../../../apps/business/documents.py#L38).
- ORM reference: [filter()](../../../../apps/business/payments.py#L62).
- ORM reference: [filter()](../../../../apps/business/reports.py#L46).
- ORM reference: [filter()](../../../../apps/business/reports.py#L74).
- ORM reference: [filter()](../../../../apps/business/visibility.py#L21).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
partner = models.ForeignKey(Partner, on_delete=models.PROTECT, related_name="documents", verbose_name="Tiers")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
