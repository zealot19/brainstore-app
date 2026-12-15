# plateforme.InstalledModule.is_system

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration.

**Model context:** The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

## Definition

- Display label: **is system**.
- Django type: `BooleanField`.
- Model attribute: `is_system`; stored value attribute: `is_system`.
- Database column: `is_system` in `plateforme_installedmodule`.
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

- [Declaration](../../../../apps/plateforme/models.py#L29).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L111).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L53).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_system = models.BooleanField(default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)
