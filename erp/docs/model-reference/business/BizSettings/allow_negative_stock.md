# business.BizSettings.allow_negative_stock

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company setting allowing stock operations to leave a negative quantity, subject to workflow validation.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Autoriser le stock négatif**.
- Django type: `BooleanField`.
- Model attribute: `allow_negative_stock`; stored value attribute: `allow_negative_stock`.
- Database column: `allow_negative_stock` in `business_bizsettings`.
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

- [Declaration](../../../../apps/business/models.py#L48).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
allow_negative_stock = models.BooleanField("Autoriser le stock négatif", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
