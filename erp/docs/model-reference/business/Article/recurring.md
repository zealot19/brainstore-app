# business.Article.recurring

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this article/service can participate in recurring subscription billing.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Récurrent (abonnement)**.
- Django type: `BooleanField`.
- Model attribute: `recurring`; stored value attribute: `recurring`.
- Database column: `recurring` in `business_article`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L242).
- ORM reference: [filter()](../../../../apps/business/views.py#L140).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
recurring = models.BooleanField("Récurrent (abonnement)", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
