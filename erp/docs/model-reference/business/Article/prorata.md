# business.Article.prorata

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this earning/subscription is adjusted proportionally for the relevant part-period, as implemented by its calculation workflow.

**Model context:** A product/service in the commerce catalogue, with pricing, stock, recurring billing and account mappings.

## Definition

- Display label: **Prorata**.
- Django type: `BooleanField`.
- Model attribute: `prorata`; stored value attribute: `prorata`.
- Database column: `prorata` in `business_article`.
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

- [Declaration](../../../../apps/business/models.py#L246).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
prorata = models.BooleanField("Prorata", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
