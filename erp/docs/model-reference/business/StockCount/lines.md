# business.StockCount.lines

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored physical-count rows and their quantities/lot context used to compare counted stock with theoretical stock. Review the count service before editing its JSON shape.

**Model context:** A physical count snapshot used to reconcile theoretical and counted stock.

## Definition

- Display label: **lines**.
- Django type: `JSONField`.
- Model attribute: `lines`; stored value attribute: `lines`.
- Database column: `lines` in `business_stockcount`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.list` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L398).
- ORM reference: [create()](../../../../apps/business/stock.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
lines = models.JSONField(default=list)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
