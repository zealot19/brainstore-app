# business.StockLot.article

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.StockLot record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** The on-hand quantity and cost of an article/packaging lot at a warehouse/location, optionally with expiry.

## Definition

- Display label: **article**.
- Django type: `ForeignKey`.
- Model attribute: `article`; stored value attribute: `article_id`.
- Database column: `article_id` in `business_stocklot`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Article](../Article/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"lots"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L325).
- Model behavior: [item()](../../../../apps/business/models.py#L343).
- ORM reference: [filter()](../../../../apps/business/reports.py#L203).
- ORM reference: [filter()](../../../../apps/business/screens.py#L433).
- ORM reference: [filter()](../../../../apps/business/stock.py#L51).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
article = models.ForeignKey(Article, null=True, blank=True, on_delete=models.PROTECT, related_name="lots")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
