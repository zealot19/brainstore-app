# business.StockMove.qty

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The quantity of article/packaging units carried by this document or stock movement.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Quantité**.
- Django type: `DecimalField`.
- Model attribute: `qty`; stored value attribute: `qty`.
- Database column: `qty` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **14** total digits, **3** decimal places.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0.001, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L368).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
qty = models.DecimalField("Quantité", validators=[MinValueValidator(Decimal("0.001"))], **Q3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
