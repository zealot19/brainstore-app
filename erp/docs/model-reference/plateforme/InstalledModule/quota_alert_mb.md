# plateforme.InstalledModule.quota_alert_mb

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured module storage-usage warning threshold in megabytes.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **Quota d'alerte**.
- Django type: `PositiveIntegerField`.
- Model attribute: `quota_alert_mb`; stored value attribute: `quota_alert_mb`.
- Database column: `quota_alert_mb` in `plateforme_installedmodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `450`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L37).
- ORM reference: [get_or_create()](../../../../apps/accounting/management/commands/enable_accounting.py#L25).
- ORM reference: [get_or_create()](../../../../apps/business/management/commands/enable_business.py#L24).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L111).
- ORM reference: [get_or_create()](../../../../apps/hr/management/commands/enable_hr.py#L25).
- ORM reference: [get_or_create()](../../../../apps/transport/management/commands/enable_booking.py#L25).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
quota_alert_mb = models.PositiveIntegerField("Quota d'alerte", default=450, validators=[MinValueValidator(1)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)
