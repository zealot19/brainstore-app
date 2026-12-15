# business.StockMove.reference

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The source voucher, receipt or external reference used to reconcile this record with supporting evidence.

**Model context:** An append-only stock movement with before/after quantities, costing and reversal lineage.

## Definition

- Display label: **Référence**.
- Django type: `CharField`.
- Model attribute: `reference`; stored value attribute: `reference`.
- Database column: `reference` in `business_stockmove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L374).
- ORM reference: [create()](../../../../apps/business/stock.py#L74).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
reference = models.CharField("Référence", max_length=30, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
