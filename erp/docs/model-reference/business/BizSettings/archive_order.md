# business.BizSettings.archive_order

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured archiving cutoff date for orders; archival processing uses it to decide which eligible records leave normal active views.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Commandes**.
- Django type: `DateField`.
- Model attribute: `archive_order`; stored value attribute: `archive_order`.
- Database column: `archive_order` in `business_bizsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L54).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
archive_order = models.DateField("Commandes", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
