# business.BizSettings.precompte_registered

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured prepayment/withholding percentage proposed for registered commercial partners.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Précompte, tiers inscrit (%)**.
- Django type: `DecimalField`.
- Model attribute: `precompte_registered`; stored value attribute: `precompte_registered`.
- Database column: `precompte_registered` in `business_bizsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"1"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Numeric precision: **5** total digits, **2** decimal places.

## Validation and lifecycle

- `django.core.validators.DecimalValidator`.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L40).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
precompte_registered = models.DecimalField("Précompte, tiers inscrit (%)", default=Decimal("1"), **R2)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
