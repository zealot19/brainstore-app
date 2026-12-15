# plateforme.InstalledModule.name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The human-readable name used to identify the record in lists and selections.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **Nom**.
- Django type: `CharField`.
- Model attribute: `name`; stored value attribute: `name`.
- Database column: `name` in `plateforme_installedmodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **60** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=60, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L24).
- Model behavior: [display_name()](../../../../apps/plateforme/models.py#L50).
- ORM reference: [get_or_create()](../../../../apps/accounting/management/commands/enable_accounting.py#L25).
- ORM reference: [get_or_create()](../../../../apps/business/management/commands/enable_business.py#L24).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L111).
- ORM reference: [get_or_create()](../../../../apps/hr/management/commands/enable_hr.py#L25).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L53).
- ORM reference: [get_or_create()](../../../../apps/transport/management/commands/enable_booking.py#L25).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
name = models.CharField("Nom", max_length=60)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
