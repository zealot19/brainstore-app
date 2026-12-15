# business.Transformation.from_article

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this business.Transformation record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** A stock conversion consuming one article quantity and producing another.

## Definition

- Display label: **from article**.
- Django type: `ForeignKey`.
- Model attribute: `from_article`; stored value attribute: `from_article_id`.
- Database column: `from_article_id` in `business_transformation`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [business.Article](../Article/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"+"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **PROTECT**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L409).
- ORM reference: [create()](../../../../apps/business/stock.py#L206).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
from_article = models.ForeignKey(Article, on_delete=models.PROTECT, related_name="+")
```

---

[How the modules communicate](../../99-intermodule-communication.md)
