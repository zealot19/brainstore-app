# business.Document.stock_moved

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The workflow marker indicating that this delivery/return already produced its stock effect; used to prevent applying the same effect twice.

**Model context:** A purchase/sale request, quote, order, delivery, return, invoice, credit note or subscription contract in a linked document chain.

## Definition

- Display label: **stock moved**.
- Django type: `BooleanField`.
- Model attribute: `stock_moved`; stored value attribute: `stock_moved`.
- Database column: `stock_moved` in `business_document`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L488).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
stock_moved = models.BooleanField(default=False, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
