# business.Document.advance_treasury

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.Document record to its associated treasury (treasury.Treasury). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **Trésorerie de l'avance**.
- Django type: `ForeignKey`.
- Model attribute: `advance_treasury`; stored value attribute: `advance_treasury_id`.
- Database column: `advance_treasury_id` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [treasury.Treasury](../../treasury/Treasury/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L478).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
advance_treasury = models.ForeignKey("treasury.Treasury", null=True, blank=True, on_delete=models.PROTECT,
                                         related_name="+", verbose_name="Trésorerie de l'avance")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
