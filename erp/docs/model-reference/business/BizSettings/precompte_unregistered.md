# business.BizSettings.precompte_unregistered

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured prepayment/withholding percentage proposed for unregistered commercial partners.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Précompte, tiers non inscrit (%)**.
- Django type: `DecimalField`.
- Model attribute: `precompte_unregistered`; stored value attribute: `precompte_unregistered`.
- Database column: `precompte_unregistered` in `business_bizsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"5"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L41).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
precompte_unregistered = models.DecimalField("Précompte, tiers non inscrit (%)", default=Decimal("5"), **R2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
