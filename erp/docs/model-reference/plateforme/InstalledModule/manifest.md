# plateforme.InstalledModule.manifest

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The installed module-package metadata (dependencies, features, functions and package identity where supplied). It describes the package; executable behavior remains in reviewed application code.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **manifest**.
- Django type: `JSONField`.
- Model attribute: `manifest`; stored value attribute: `manifest`.
- Database column: `manifest` in `plateforme_installedmodule`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L39).
- ORM reference: [get_or_create()](../../../../apps/accounting/management/commands/enable_accounting.py#L25).
- ORM reference: [get_or_create()](../../../../apps/business/management/commands/enable_business.py#L24).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L111).
- ORM reference: [get_or_create()](../../../../apps/hr/management/commands/enable_hr.py#L25).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L53).
- ORM reference: [get_or_create()](../../../../apps/transport/management/commands/enable_booking.py#L25).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
manifest = models.JSONField(default=dict, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
