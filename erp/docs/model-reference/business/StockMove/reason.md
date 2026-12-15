# business.StockMove.reason

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The recorded business reason for this decision, movement or adjustment.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Motif**.
- Django type: `CharField`.
- Model attribute: `reason`; stored value attribute: `reason`.
- Database column: `reason` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L377).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reason = models.CharField("Motif", max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
