# business.BizSettings.archive_quote

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured archiving cutoff date for quotes; archival processing uses it to decide which eligible records leave normal active views.

**Model context:** Company commercial tax, credit, stock, default-payment and archiving policy.

## Definition

- Display label: **Devis**.
- Django type: `DateField`.
- Model attribute: `archive_quote`; stored value attribute: `archive_quote`.
- Database column: `archive_quote` in `business_bizsettings`.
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

- [Declaration](../../../../apps/business/models.py#L53).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
archive_quote = models.DateField("Devis", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
