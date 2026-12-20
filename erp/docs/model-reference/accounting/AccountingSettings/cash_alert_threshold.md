# accounting.AccountingSettings.cash_alert_threshold

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured XAF cash-balance threshold used by accounting dashboard alerts.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Seuil d'alerte de trésorerie (XAF)**.
- Django type: `BigIntegerField`.
- Model attribute: `cash_alert_threshold`; stored value attribute: `cash_alert_threshold`.
- Database column: `cash_alert_threshold` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `10000000`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
cash_alert_threshold = models.BigIntegerField("Seuil d'alerte de trésorerie (XAF)", default=10_000_000,
                                                  validators=[MinValueValidator(0)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
