# transport.OperationType.receipt_required

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this transport operation type requires supporting receipt evidence in its workflow.

**Model context:** A classified treasury expense/receipt type with default amount and ledger-account mapping.

## Definition

- Display label: **Pièce requise**.
- Django type: `BooleanField`.
- Model attribute: `receipt_required`; stored value attribute: `receipt_required`.
- Database column: `receipt_required` in `transport_operationtype`.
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

- [Declaration](../../../../apps/transport/models.py#L234).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
receipt_required = models.BooleanField("Pièce requise", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
